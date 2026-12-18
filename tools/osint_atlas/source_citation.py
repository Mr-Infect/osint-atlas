"""Source provenance, citation ledger, and circular-reporting detector.

Evaluates a JSON citation collection to verify canonical URLs, Admiralty grades,
and origin_id independence—warning whenever multiple citations collapse onto
a single primary origin (circular reporting).

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from collections.abc import Sequence
from pathlib import Path

from osint_atlas.logging_utils import configure_logging
from osint_atlas.url_normalizer import normalize_url

ADMIRALTY_RE = re.compile(r"^[A-F][1-6]$")


def audit_citations(path: Path) -> dict[str, object]:
    """Validate citation fields and detect circular-reporting clusters."""
    if not path.is_file():
        raise FileNotFoundError(f"Citation ledger not found: {path}")

    data = json.loads(path.read_text(encoding="utf-8"))
    citations = data.get("citations", []) if isinstance(data, dict) else data
    if not isinstance(citations, list) or not citations:
        raise ValueError("Citation JSON must contain a non-empty 'citations' list.")

    by_origin: dict[str, list[str]] = defaultdict(list)
    normalized_rows: list[dict[str, str]] = []
    warnings: list[str] = []

    for idx, item in enumerate(citations, start=1):
        cid = str(item.get("id", f"CIT-{idx}"))
        url = normalize_url(str(item["url"]))
        admiralty = str(item.get("admiralty", "F6")).upper()
        if not ADMIRALTY_RE.match(admiralty):
            raise ValueError(f"{cid}: invalid Admiralty rating '{admiralty}' (expected A1..F6).")
        origin_id = str(item.get("origin_id", cid)).strip()
        by_origin[origin_id].append(cid)
        normalized_rows.append(
            {
                "id": cid,
                "url": url,
                "admiralty": admiralty,
                "origin_id": origin_id,
                "accessed_utc": str(item.get("accessed_utc", "")),
            }
        )

    circular_clusters = {k: v for k, v in by_origin.items() if len(v) > 1}
    for origin, cids in circular_clusters.items():
        warnings.append(
            f"Circular reporting cluster '{origin}': {len(cids)} sources ({', '.join(cids)}) "
            "share one underlying origin and count as 1 independent source."
        )

    return {
        "total_citations": len(normalized_rows),
        "independent_origin_count": len(by_origin),
        "circular_clusters": circular_clusters,
        "warnings": warnings,
        "citations": normalized_rows,
    }


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-cite."""
    parser = argparse.ArgumentParser(
        prog="osint-cite",
        description="Audit OSINT source citations and detect circular reporting clusters.",
    )
    parser.add_argument("citations_path", type=Path, help="Path to citations JSON ledger")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument(
        "--log-level", default="WARNING", choices=("DEBUG", "INFO", "WARNING", "ERROR")
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-cite."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=args.json)

    try:
        report = audit_citations(args.citations_path)
        if args.json:
            print(json.dumps(report, indent=2))
        else:
            print(
                f"Total Citations: {report['total_citations']} | "
                f"Independent Origins: {report['independent_origin_count']}"
            )
            for w in report["warnings"]:  # type: ignore[attr-defined]
                print(f"WARNING: {w}")
        return 0
    except (FileNotFoundError, ValueError, OSError, KeyError, json.JSONDecodeError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
