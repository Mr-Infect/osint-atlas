"""Conflict-aware temporal normalization & HTML timeline reconstructor (`Local processing`).

Preserves original timestamp strings, normalizes mixed formats into ISO 8601 UTC (`Z`),
computes clock-drift uncertainty ranges, detects contradictory causal ordering, and exports
XSS-escaped interactive HTML/JSON timelines.
MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import html
import json
import sys
from collections.abc import Sequence
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

from osint_atlas.logging_utils import configure_logging


def normalize_to_utc(raw_ts: str) -> str:
    """Parse ISO 8601, RFC 2822, or common unambiguous datetime strings into UTC 'Z'."""
    s = raw_ts.strip()
    dt: datetime | None = None
    try:
        dt = datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        try:
            dt = parsedate_to_datetime(s)
        except (TypeError, ValueError):
            for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y/%m/%d %H:%M:%S"):
                try:
                    dt = datetime.strptime(s, fmt).replace(tzinfo=timezone.utc)
                    break
                except ValueError:
                    continue
    if dt is None:
        raise ValueError(f"Unrecognized timestamp format: '{raw_ts}'")
    dt = dt.replace(tzinfo=timezone.utc) if dt.tzinfo is None else dt.astimezone(timezone.utc)
    return dt.isoformat().replace("+00:00", "Z")


def reconstruct_timeline(events: list[dict[str, object]]) -> dict[str, object]:
    """Sort normalized events chronologically and flag causal/timestamp contradictions."""
    normalized: list[dict[str, object]] = []
    for idx, ev in enumerate(events, start=1):
        eid = str(ev.get("event_id") or f"EVT-{idx:03d}")
        raw_ts = str(ev.get("timestamp", "")).strip()
        if not raw_ts:
            raise ValueError(f"{eid}: missing 'timestamp'.")
        utc_str = normalize_to_utc(raw_ts)
        dt = datetime.fromisoformat(utc_str.replace("Z", "+00:00"))
        drift = int(str(ev.get("uncertainty_seconds", 0)))
        normalized.append(
            {
                "event_id": eid,
                "utc_timestamp": utc_str,
                "window_start_utc": (
                    (dt - timedelta(seconds=drift)).isoformat().replace("+00:00", "Z")
                ),
                "window_end_utc": (
                    (dt + timedelta(seconds=drift)).isoformat().replace("+00:00", "Z")
                ),
                "original_timestamp": raw_ts,
                "timestamp_kind": str(ev.get("timestamp_kind", "observation")),
                "uncertainty_seconds": drift,
                "title": str(ev.get("title", "")),
                "source_id": str(ev.get("source_id", "unknown")),
                "evidence_ref": str(ev.get("evidence_ref", "")),
                "precedes_event_id": ev.get("precedes_event_id"),
            }
        )

    normalized.sort(key=lambda r: (str(r["utc_timestamp"]), str(r["event_id"])))
    by_id = {str(r["event_id"]): r for r in normalized}
    contradictions: list[dict[str, str]] = []

    for r in normalized:
        target = r.get("precedes_event_id")
        if target and str(target) in by_id:
            tgt_row = by_id[str(target)]
            if str(r["utc_timestamp"]) > str(tgt_row["utc_timestamp"]):
                contradictions.append(
                    {
                        "early_claim_id": str(r["event_id"]),
                        "later_target_id": str(target),
                        "detail": (
                            f"{r['event_id']} ({r['utc_timestamp']}) claims to precede "
                            f"{target} ({tgt_row['utc_timestamp']})."
                        ),
                    }
                )

    return {
        "event_count": len(normalized),
        "contradictions_detected": contradictions,
        "events": normalized,
    }


def export_timeline_html(timeline: dict[str, object], out_path: Path) -> None:
    """Render an XSS-escaped static HTML timeline review table."""
    rows_html: list[str] = []
    for ev in timeline.get("events", []):  # type: ignore[attr-defined]
        if not isinstance(ev, dict):
            continue
        rows_html.append(
            "<tr>"
            f"<td><code>{html.escape(str(ev['event_id']))}</code></td>"
            f"<td><code>{html.escape(str(ev['utc_timestamp']))}</code>"
            f"<br><small>orig: {html.escape(str(ev['original_timestamp']))}</small></td>"
            f"<td>{html.escape(str(ev['timestamp_kind']))} "
            f"(+/-{html.escape(str(ev['uncertainty_seconds']))}s)</td>"
            f"<td>{html.escape(str(ev['title']))}</td>"
            f"<td>{html.escape(str(ev['source_id']))} "
            f"<code>{html.escape(str(ev['evidence_ref']))}</code></td>"
            "</tr>"
        )
    doc = (
        "<!doctype html><html lang='en'><head><meta charset='utf-8'>"
        "<title>OSINT-ATLAS Reconstructed Timeline</title>"
        "<style>body{font-family:sans-serif;margin:2rem;background:#0f172a;color:#e2e8f0}"
        "table{width:100%;border-collapse:collapse}th,td{border:1px solid #334155;padding:.5rem}"
        "th{background:#1e293b;text-align:left}code{color:#38bdf8}</style></head><body>"
        f"<h1>Chronological Event Timeline ({len(rows_html)} events)</h1>"
        "<table><thead><tr><th>ID</th><th>UTC (&amp; Original)</th><th>Kind / Uncertainty</th>"
        "<th>Event Description</th><th>Source &amp; Evidence Ref</th></tr></thead>"
        f"<tbody>{''.join(rows_html)}</tbody></table></body></html>\n"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(doc, encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-timeline."""
    p = argparse.ArgumentParser(
        prog="osint-timeline",
        description="Normalize mixed timestamps to UTC and flag chronological contradictions.",
    )
    p.add_argument("input", help="JSON file holding 'events' list")
    p.add_argument("--html", default=None, help="Optional HTML timeline export path")
    p.add_argument("-o", "--output", default=None, help="Optional JSON output path")
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-timeline."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        raw = json.loads(Path(args.input).read_text(encoding="utf-8"))
        ev_list = raw.get("events", raw) if isinstance(raw, dict) else raw
        if not isinstance(ev_list, list):
            raise ValueError("Input must contain an events array.")
        res = reconstruct_timeline(ev_list)
        if args.html:
            export_timeline_html(res, Path(args.html))
        out = json.dumps(res, indent=2)
        if args.output:
            Path(args.output).write_text(out + "\n", encoding="utf-8")
        else:
            print(out)
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        logger.error("Timeline reconstruction failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
