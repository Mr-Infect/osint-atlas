"""Allowlisted public security advisory XML/RSS/JSON ingestor (`Local processing`).

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
import xml.etree.ElementTree as ET
from collections.abc import Sequence
from pathlib import Path

from osint_atlas.dw_ioc_extractor import extract_indicators
from osint_atlas.logging_utils import configure_logging


def ingest_advisory_feed(path: Path) -> dict[str, object]:
    """Parse local public advisory JSON or RSS XML cleanly and extract CVEs & TTPs."""
    if not path.is_file():
        raise FileNotFoundError(f"Advisory file not found: {path}")
    text = path.read_text(encoding="utf-8")
    items: list[dict[str, object]] = []

    if path.suffix.lower() in {".xml", ".rss"}:
        root = ET.fromstring(text)
        for idx, item in enumerate(root.findall(".//item"), start=1):
            title = item.findtext("title", default="")
            desc = item.findtext("description", default="")
            ext = extract_indicators(f"{title} {desc}")
            items.append(
                {
                    "id": item.findtext("guid", default=f"XML-{idx}"),
                    "title": title,
                    "published_utc": item.findtext("pubDate", default=""),
                    "cves": ext["cves"],
                    "attack_techniques": ext["attack_techniques"],
                }
            )
    else:
        raw = json.loads(text)
        rows = raw.get("advisories", raw) if isinstance(raw, dict) else raw
        for idx, r in enumerate(rows if isinstance(rows, list) else [], start=1):
            ext = extract_indicators(json.dumps(r))
            items.append(
                {
                    "id": r.get("id", f"ADV-{idx}"),
                    "title": r.get("title", ""),
                    "published_utc": r.get("published_utc", ""),
                    "admiralty": r.get("admiralty", "C3"),
                    "cves": ext["cves"],
                    "attack_techniques": ext["attack_techniques"],
                }
            )

    return {"advisory_count": len(items), "advisories": items}


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-dw-advisory."""
    p = argparse.ArgumentParser(
        prog="osint-dw-advisory",
        description="Normalize local RSS/XML or JSON defensive advisories offline.",
    )
    p.add_argument("input", help="Path to local advisory JSON or RSS XML fixture")
    p.add_argument("-o", "--output", default=None)
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-dw-advisory."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        out = json.dumps(ingest_advisory_feed(Path(args.input)), indent=2)
        if args.output:
            Path(args.output).write_text(out, encoding="utf-8")
        else:
            print(out)
        return 0
    except (OSError, ValueError, ET.ParseError) as exc:
        logger.error("Advisory ingest failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
