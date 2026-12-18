"""Admiralty Code source reliability & information credibility worksheet generator.

Grades sources qualitatively (`A`–`F` reliability x `1`–`6` credibility), detects dependent
circular reporting provenance chains, and refuses to convert ordinal ratings into arbitrary
numerical probabilities.
MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from collections.abc import Sequence
from dataclasses import asdict, dataclass
from pathlib import Path

from osint_atlas.logging_utils import configure_logging

RELIABILITY_SCALE: dict[str, str] = {
    "A": "Completely reliable",
    "B": "Usually reliable",
    "C": "Fairly reliable",
    "D": "Not usually reliable",
    "E": "Unreliable",
    "F": "Reliability cannot be judged",
}

CREDIBILITY_SCALE: dict[str, str] = {
    "1": "Confirmed by other independent sources",
    "2": "Probably true",
    "3": "Possibly true",
    "4": "Doubtful",
    "5": "Improbable",
    "6": "Truth cannot be judged",
}


@dataclass(frozen=True)
class EvaluatedSourceItem:
    """Single source evaluation record preserving independence and provenance."""

    item_id: str
    source_id: str
    root_origin_id: str
    reliability_code: str
    credibility_code: str
    admiralty_grade: str
    reliability_label: str
    credibility_label: str
    is_independent: bool
    caveats: list[str]


def evaluate_sources(items: list[dict[str, object]]) -> dict[str, object]:
    """Grade source items with Admiralty codes and expose circular dependencies."""
    by_root: dict[str, list[str]] = defaultdict(list)
    records: list[EvaluatedSourceItem] = []

    for idx, raw in enumerate(items, start=1):
        item_id = str(raw.get("item_id") or f"SRC-{idx:03d}")
        source_id = str(raw.get("source_id") or "unknown_source")
        root_id = str(raw.get("root_origin_id") or source_id)
        rel = str(raw.get("reliability", "F")).strip().upper()
        cred = str(raw.get("credibility", "6")).strip()
        if rel not in RELIABILITY_SCALE:
            raise ValueError(f"{item_id}: invalid Admiralty reliability code '{rel}' (use A-F).")
        if cred not in CREDIBILITY_SCALE:
            raise ValueError(f"{item_id}: invalid Admiralty credibility code '{cred}' (use 1-6).")

        by_root[root_id].append(item_id)
        caveats: list[str] = []
        if root_id != source_id:
            caveats.append(f"Secondary copy originating from '{root_id}'; verify independence.")
        if rel in ("A", "B") and cred in ("4", "5"):
            caveats.append(
                "High historical reliability reported improbable content (check error/spoof)."
            )
        if rel in ("D", "E") and cred in ("1", "2"):
            caveats.append("Low-reliability source corroborated by external primary telemetry.")

        records.append(
            EvaluatedSourceItem(
                item_id=item_id,
                source_id=source_id,
                root_origin_id=root_id,
                reliability_code=rel,
                credibility_code=cred,
                admiralty_grade=f"{rel}{cred}",
                reliability_label=RELIABILITY_SCALE[rel],
                credibility_label=CREDIBILITY_SCALE[cred],
                is_independent=(root_id == source_id and len(by_root[root_id]) == 1),
                caveats=caveats,
            )
        )

    circular_clusters = {r: ids for r, ids in by_root.items() if len(ids) > 1}
    return {
        "total_items": len(records),
        "independent_root_count": len(by_root),
        "circular_reporting_clusters": circular_clusters,
        "items": [asdict(r) for r in records],
        "methodological_note": (
            "Admiralty grades are ordinal quality ratings, NOT numerical probabilities. "
            "Multiple citations sharing a single root_origin_id count as one source."
        ),
    }


def render_worksheet_markdown(result: dict[str, object]) -> str:
    """Format evaluated sources into a human-reviewable Markdown grading worksheet."""
    lines = [
        "# Admiralty Source & Information Grading Worksheet",
        "",
        f"- **Total Evaluated Items**: {result['total_items']}",
        f"- **Distinct Independent Root Origins**: {result['independent_root_count']}",
        "",
        "| Item ID | Source ID | Root Origin | Grade | Reliability | Credibility | Caveats |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    raw_items = result.get("items", [])
    if isinstance(raw_items, list):
        for r in raw_items:
            if not isinstance(r, dict):
                continue
            cav = "; ".join(str(c) for c in r.get("caveats", [])) or "None"
            lines.append(
                f"| {r['item_id']} | {r['source_id']} | {r['root_origin_id']} | "
                f"**{r['admiralty_grade']}** | {r['reliability_label']} | "
                f"{r['credibility_label']} | {cav} |"
            )
    clusters = result.get("circular_reporting_clusters", {})
    if isinstance(clusters, dict) and clusters:
        lines.extend(["", "## Circular Reporting Warnings"])
        for root, ids in sorted(clusters.items()):
            lines.append(f"- Root origin `{root}` echoed across items: {', '.join(ids)}")
    lines.extend(["", f"> {result['methodological_note']}"])
    return "\n".join(lines) + "\n"


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-source-eval."""
    p = argparse.ArgumentParser(
        prog="osint-source-eval",
        description="Evaluate Admiralty source grades & circular reporting provenance.",
    )
    p.add_argument("input", help="JSON file containing source items list or {'items': [...]}")
    p.add_argument("--markdown", default=None, help="Optional Markdown worksheet output path")
    p.add_argument("-o", "--output", default=None, help="Optional JSON output path")
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-source-eval."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        raw = json.loads(Path(args.input).read_text(encoding="utf-8"))
        items = raw.get("items", raw) if isinstance(raw, dict) else raw
        if not isinstance(items, list):
            raise ValueError("Input JSON must be a list of source objects or {'items': [...]}.")
        res = evaluate_sources(items)
        if args.markdown:
            Path(args.markdown).write_text(render_worksheet_markdown(res), encoding="utf-8")
        out = json.dumps(res, indent=2)
        if args.output:
            Path(args.output).write_text(out + "\n", encoding="utf-8")
        else:
            print(out)
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        logger.error("Source evaluation failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
