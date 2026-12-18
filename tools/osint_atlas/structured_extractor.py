"""Structured document extractor for local HTML, XML, JSON, and CSV fixtures.

Extracts HTML tables, links, `<meta>` tags, and embedded `application/ld+json` blocks
safely using only the Python standard library.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
import xml.etree.ElementTree as ET
from collections.abc import Sequence
from html.parser import HTMLParser
from pathlib import Path

from osint_atlas.logging_utils import configure_logging


class _StructuredHtmlParser(HTMLParser):
    """Extract title, meta tags, links, JSON-LD scripts, and HTML table rows."""

    def __init__(self) -> None:
        super().__init__()
        self.title = ""
        self.links: list[str] = []
        self.meta: dict[str, str] = {}
        self.json_ld: list[object] = []
        self.tables: list[list[list[str]]] = []

        self._in_title = False
        self._in_ld = False
        self._ld_buf: list[str] = []
        self._in_table = False
        self._cur_table: list[list[str]] = []
        self._cur_row: list[str] = []
        self._in_cell = False
        self._cell_buf: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        t = tag.lower()
        if t == "title":
            self._in_title = True
        elif t == "a" and attr_map.get("href"):
            self.links.append(attr_map["href"])
        elif t == "meta":
            name = attr_map.get("name") or attr_map.get("property")
            if name and "content" in attr_map:
                self.meta[name] = attr_map["content"]
        elif t == "script" and attr_map.get("type", "").lower() == "application/ld+json":
            self._in_ld = True
            self._ld_buf = []
        elif t == "table":
            self._in_table = True
            self._cur_table = []
        elif t == "tr" and self._in_table:
            self._cur_row = []
        elif t in ("td", "th") and self._in_table:
            self._in_cell = True
            self._cell_buf = []

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t == "title":
            self._in_title = False
        elif t == "script" and self._in_ld:
            self._in_ld = False
            raw_ld = "".join(self._ld_buf).strip()
            if raw_ld:
                self.json_ld.append(json.loads(raw_ld))
        elif t in ("td", "th") and self._in_cell:
            self._in_cell = False
            self._cur_row.append(" ".join("".join(self._cell_buf).split()))
        elif t == "tr" and self._in_table and self._cur_row:
            self._cur_table.append(self._cur_row)
        elif t == "table" and self._in_table:
            self._in_table = False
            if self._cur_table:
                self.tables.append(self._cur_table)

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title += data.strip()
        elif self._in_ld:
            self._ld_buf.append(data)
        elif self._in_cell:
            self._cell_buf.append(data)


def extract_html_structure(path: Path) -> dict[str, object]:
    """Parse HTML file into title, links, meta tags, JSON-LD blocks, and tables."""
    if not path.is_file():
        raise FileNotFoundError(f"HTML file not found: {path}")
    parser = _StructuredHtmlParser()
    parser.feed(path.read_text(encoding="utf-8"))
    table_dicts: list[list[dict[str, str]]] = []
    for tbl in parser.tables:
        if len(tbl) >= 2:
            headers = tbl[0]
            rows = [dict(zip(headers, r, strict=False)) for r in tbl[1:]]
            table_dicts.append(rows)
    return {
        "title": parser.title,
        "links": parser.links,
        "meta": parser.meta,
        "json_ld": parser.json_ld,
        "tables": table_dicts,
    }


def extract_xml_records(path: Path, item_tag: str = "record") -> list[dict[str, str]]:
    """Safely extract flat child elements from repeating XML tags."""
    if not path.is_file():
        raise FileNotFoundError(f"XML file not found: {path}")
    root = ET.fromstring(path.read_text(encoding="utf-8"))
    records: list[dict[str, str]] = []
    for node in root.findall(f".//{item_tag}"):
        row: dict[str, str] = {}
        for k, v in node.attrib.items():
            row[f"@{k}"] = v
        for child in node:
            row[child.tag] = (child.text or "").strip()
        records.append(row)
    return records


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-extract."""
    parser = argparse.ArgumentParser(
        prog="osint-extract",
        description="Extract structured tables, JSON-LD, and XML records locally.",
    )
    sub = parser.add_subparsers(dest="kind", required=True)
    html_p = sub.add_parser("html", help="Extract HTML tables, links, meta, and JSON-LD")
    html_p.add_argument("path", type=Path)
    xml_p = sub.add_parser("xml", help="Extract repeating XML elements")
    xml_p.add_argument("path", type=Path)
    xml_p.add_argument("--tag", default="record")
    parser.add_argument("--json", action="store_true", help="Emit formatted JSON")
    parser.add_argument(
        "--log-level", default="WARNING", choices=("DEBUG", "INFO", "WARNING", "ERROR")
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-extract."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=args.json)

    try:
        if args.kind == "html":
            out: object = extract_html_structure(args.path)
        else:
            out = extract_xml_records(args.path, item_tag=args.tag)
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 0
    except (FileNotFoundError, ValueError, OSError, ET.ParseError, json.JSONDecodeError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
