"""Automated allowlisted Dark Web intelligence monitoring & triage pipeline (`Local processing`).

Ingests approved advisory/range feeds, deduplicates items, extracts IOCs, prioritizes
watch-domain hits cleanly, and outputs human-review alerts + Markdown report.
MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path

from osint_atlas.dw_collector import collect_allowlisted
from osint_atlas.dw_deduplicator import deduplicate_intelligence_items
from osint_atlas.dw_ioc_extractor import extract_indicators
from osint_atlas.logging_utils import configure_logging


def run_monitoring_pipeline(feeds: list[str], *, watch_domain: str) -> dict[str, object]:
    """Run bounded collect -> dedup -> extract -> prioritize monitoring workflow."""
    raw_items: list[dict[str, object]] = []
    provenance: list[dict[str, object]] = []

    for f in feeds:
        cap = collect_allowlisted(f)
        provenance.append(
            {"source": f, "sha256": cap["sha256"], "acquired_utc": cap["acquired_utc"]}
        )
        raw_text = Path(f).read_text(encoding="utf-8") if not f.startswith("http") else ""
        if not raw_text:
            cap_q = collect_allowlisted(f, query="")
            raw_text = json.dumps(cap_q)
        try:
            parsed = json.loads(raw_text)
            rows = (
                parsed
                if isinstance(parsed, list)
                else next((v for v in parsed.values() if isinstance(v, list)), [parsed])
            )
            raw_items.extend(r for r in rows if isinstance(r, dict))
        except json.JSONDecodeError:
            raw_items.append({"id": f, "raw_text": raw_text})

    dedup = deduplicate_intelligence_items(raw_items)
    watch_hits: list[dict[str, object]] = []
    all_blob = json.dumps(dedup["deduplicated_items"])
    iocs = extract_indicators(all_blob)

    for entry in dedup["deduplicated_items"]:  # type: ignore[attr-defined]
        txt = json.dumps(entry).lower()
        if watch_domain.lower() in txt:
            watch_hits.append(
                {
                    "canonical_id": entry["canonical_id"],
                    "priority": "HIGH_ANALYST_REVIEW",
                    "matched_watch": watch_domain,
                }
            )

    return {
        "watch_domain": watch_domain,
        "provenance": provenance,
        "raw_items": dedup["input_count"],
        "unique_items": dedup["unique_count"],
        "duplicates_suppressed": dedup["duplicates_suppressed"],
        "watch_domain_alerts": watch_hits,
        "extracted_iocs": iocs,
        "human_review_required": True,
    }


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-dw-monitor."""
    p = argparse.ArgumentParser(
        prog="osint-dw-monitor",
        description="Run allowlisted defensive CTI feed collection, dedup & prioritization.",
    )
    p.add_argument(
        "--feeds", nargs="+", required=True, help="Allowlisted local files or 127.0.0.1 URLs"
    )
    p.add_argument("--watch-domain", required=True, help="Monitored organizational domain")
    p.add_argument("--out", default=None)
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-dw-monitor."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        res = run_monitoring_pipeline(args.feeds, watch_domain=args.watch_domain)
        out = json.dumps(res, indent=2)
        if args.out:
            Path(args.out).write_text(out, encoding="utf-8")
        else:
            print(out)
        return 0
    except (OSError, ValueError) as exc:
        logger.error("Monitoring pipeline failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
