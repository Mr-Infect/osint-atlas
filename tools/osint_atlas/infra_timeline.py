"""Unified UTC infrastructure timeline builder merging historical DNS, RDAP, and CT events.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path

from osint_atlas.logging_utils import configure_logging


def merge_infra_timeline(
    *,
    dns_history: list[dict[str, object]] | None = None,
    rdap_records: list[dict[str, object]] | None = None,
    ct_entries: list[dict[str, object]] | None = None,
) -> dict[str, object]:
    """Combine historical DNS shifts, RDAP events, and CT issuances into sorted UTC order."""
    timeline: list[dict[str, object]] = []

    for rec in dns_history or []:
        ts = str(rec.get("first_seen") or rec.get("timestamp") or "")
        if ts:
            rdata_s = rec.get("rdata", "")
            last_s = rec.get("last_seen", ts)
            timeline.append(
                {
                    "timestamp_utc": ts,
                    "source": "passive_dns",
                    "entity": str(rec.get("qname", "")),
                    "detail": f"{rec.get('rrtype', 'A')} -> {rdata_s} (last_seen={last_s})",
                }
            )

    for rd in rdap_records or []:
        name = str(rd.get("ldhName") or rd.get("handle") or rd.get("name") or "")
        raw_evs = rd.get("events")
        for ev in raw_evs if isinstance(raw_evs, list) else []:
            if isinstance(ev, dict) and ev.get("eventDate"):
                timeline.append(
                    {
                        "timestamp_utc": str(ev["eventDate"]),
                        "source": "rdap",
                        "entity": name,
                        "detail": f"RDAP event: {ev.get('eventAction', 'unknown')}",
                    }
                )

    for ct in ct_entries or []:
        ts = str(ct.get("not_before") or "")
        if ts:
            sans = ct.get("san_domains") or []
            cser = ct.get("serial_number", ct.get("serial", ""))
            n_sans = len(sans) if isinstance(sans, list) else 0
            timeline.append(
                {
                    "timestamp_utc": ts,
                    "source": "ct_log",
                    "entity": str(
                        sans[0] if isinstance(sans, list) and sans else ct.get("issuer", "cert")
                    ),
                    "detail": f"Cert serial={cser} SANs={n_sans}",
                }
            )

    timeline.sort(key=lambda e: str(e["timestamp_utc"]))
    return {"event_count": len(timeline), "events": timeline}


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-infra-time."""
    p = argparse.ArgumentParser(
        prog="osint-infra-time",
        description="Merge historical DNS, RDAP, and CT records into a sorted UTC timeline.",
    )
    p.add_argument("--dns", default=None, help="Historical DNS JSON path")
    p.add_argument("--rdap", default=None, help="RDAP JSON path")
    p.add_argument("--ct", default=None, help="CT log JSON path")
    p.add_argument("-o", "--output", default=None, help="Write JSON timeline to file")
    return p


def _load_list(path_str: str | None, key: str) -> list[dict[str, object]]:
    if not path_str:
        return []
    raw = json.loads(Path(path_str).read_text(encoding="utf-8"))
    if isinstance(raw, list):
        return raw
    if isinstance(raw, dict):
        val = raw.get(key) or raw.get("records") or raw.get("entries")
        if isinstance(val, list):
            return val
        return [raw]
    return []


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-infra-time."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        res = merge_infra_timeline(
            dns_history=_load_list(args.dns, "history"),
            rdap_records=_load_list(args.rdap, "records"),
            ct_entries=_load_list(args.ct, "entries"),
        )
        out = json.dumps(res, indent=2)
        if args.output:
            Path(args.output).write_text(out, encoding="utf-8")
        else:
            print(out)
        return 0
    except (OSError, ValueError) as exc:
        logger.error("Timeline merge failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
