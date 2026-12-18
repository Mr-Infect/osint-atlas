"""Search engine result comparison utility using imported or synthetic SERP fixtures.

Normalizes URLs, computes pairwise Jaccard overlap across engines, and highlights
unique discoveries surfaced by one engine and missed by others.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path
from urllib.parse import urlparse

from osint_atlas.logging_utils import configure_logging
from osint_atlas.url_normalizer import normalize_url


def load_serp_fixture(path: Path) -> tuple[str, list[str]]:
    """Load an engine name and normalized unique URL list from a SERP JSON file."""
    if not path.is_file():
        raise FileNotFoundError(f"SERP file not found: {path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    engine = str(data.get("engine", path.stem))
    urls: list[str] = []
    seen: set[str] = set()
    for item in data.get("results", []):
        raw_u = str(item["url"]) if isinstance(item, dict) else str(item)
        norm = normalize_url(raw_u)
        if norm not in seen:
            seen.add(norm)
            urls.append(norm)
    return engine, urls


def compare_serps(serp_paths: Sequence[Path]) -> dict[str, object]:
    """Compare two or more SERP result files."""
    if len(serp_paths) < 2:
        raise ValueError("Provide at least two SERP JSON files to compare.")

    engine_sets: dict[str, set[str]] = {}
    for p in serp_paths:
        eng, urls = load_serp_fixture(p)
        engine_sets[eng] = set(urls)

    names = list(engine_sets)
    pairwise: dict[str, float] = {}
    for i, a in enumerate(names):
        for b in names[i + 1 :]:
            union = engine_sets[a] | engine_sets[b]
            inter = engine_sets[a] & engine_sets[b]
            jaccard = round(len(inter) / len(union), 4) if union else 1.0
            pairwise[f"{a}_vs_{b}"] = jaccard

    unique_by_engine: dict[str, list[str]] = {}
    for eng, eng_urls in engine_sets.items():
        others: set[str] = set()
        for other_eng, other_urls in engine_sets.items():
            if other_eng != eng:
                others |= other_urls
        unique_by_engine[eng] = sorted(eng_urls - others)

    all_urls = set().union(*engine_sets.values())
    all_domains = sorted({urlparse(u).netloc for u in all_urls})

    return {
        "engines": {k: len(v) for k, v in engine_sets.items()},
        "total_unique_urls": len(all_urls),
        "unique_domains": all_domains,
        "pairwise_jaccard_overlap": pairwise,
        "unique_to_engine": unique_by_engine,
    }


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-search-compare."""
    parser = argparse.ArgumentParser(
        prog="osint-search-compare",
        description="Compare search engine result sets for index overlap and unique findings.",
    )
    parser.add_argument("serp_files", nargs="+", type=Path, help="SERP JSON fixture files")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument(
        "--log-level", default="WARNING", choices=("DEBUG", "INFO", "WARNING", "ERROR")
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-search-compare."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=args.json)

    try:
        report = compare_serps(args.serp_files)
        if args.json:
            print(json.dumps(report, indent=2))
        else:
            print(f"Total unique normalized URLs: {report['total_unique_urls']}")
            print(f"Pairwise Jaccard overlap: {report['pairwise_jaccard_overlap']}")
            unique_map = report["unique_to_engine"]
            assert isinstance(unique_map, dict)
            for eng, ulist in unique_map.items():
                print(f"  Unique to {eng} ({len(ulist)}): {', '.join(ulist) or 'none'}")
        return 0
    except (FileNotFoundError, ValueError, OSError, json.JSONDecodeError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
