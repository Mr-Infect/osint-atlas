"""Dark Web claim and IOC deduplication utility preventing circular double-counting.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path

from osint_atlas.dw_ioc_extractor import extract_indicators
from osint_atlas.logging_utils import configure_logging


def deduplicate_intelligence_items(items: list[dict[str, object]]) -> dict[str, object]:
    """Group intelligence items sharing core IOC sets or matching CVE+domain cores."""
    unique: list[dict[str, object]] = []
    echo_clusters: dict[str, list[str]] = {}

    for item in items:
        item_id = str(item.get("id") or len(unique) + 1)
        blob = json.dumps(item, sort_keys=True)
        extracted = extract_indicators(blob)
        raw_cves = extracted.get("cves", [])
        raw_domains = extracted.get("domains", [])
        raw_sha = extracted.get("sha256", [])
        cves_part = [str(x) for x in raw_cves] if isinstance(raw_cves, list) else []
        dom_part = (
            [str(d["raw"]) for d in raw_domains if isinstance(d, dict) and "raw" in d]
            if isinstance(raw_domains, list)
            else []
        )
        sha_part = [str(x) for x in raw_sha] if isinstance(raw_sha, list) else []
        sig_parts = cves_part + dom_part + sha_part
        sig_key = "|".join(sorted(set(str(x) for x in sig_parts))) or f"raw:{item_id}"
        if sig_key in echo_clusters:
            echo_clusters[sig_key].append(item_id)
        else:
            echo_clusters[sig_key] = [item_id]
            unique.append({"canonical_id": item_id, "signature_key": sig_key, "item": item})

    duplicates_suppressed = sum(len(v) - 1 for v in echo_clusters.values() if len(v) > 1)
    return {
        "input_count": len(items),
        "unique_count": len(unique),
        "duplicates_suppressed": duplicates_suppressed,
        "echo_clusters": {k: v for k, v in echo_clusters.items() if len(v) > 1},
        "deduplicated_items": unique,
    }


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-dw-dedup."""
    p = argparse.ArgumentParser(
        prog="osint-dw-dedup",
        description="Deduplicate re-syndicated advisories and duplicate threat claims offline.",
    )
    p.add_argument("input", help="JSON file holding advisories or claims list")
    p.add_argument("-o", "--output", default=None)
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-dw-dedup."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        raw = json.loads(Path(args.input).read_text(encoding="utf-8"))
        items = (
            raw
            if isinstance(raw, list)
            else next((v for v in raw.values() if isinstance(v, list)), [raw])
        )
        out = json.dumps(deduplicate_intelligence_items(items), indent=2)
        if args.output:
            Path(args.output).write_text(out, encoding="utf-8")
        else:
            print(out)
        return 0
    except (OSError, ValueError) as exc:
        logger.error("Deduplication failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
