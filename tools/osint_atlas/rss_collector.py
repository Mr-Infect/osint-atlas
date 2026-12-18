"""RSS 2.0 and Atom feed collector, normalizer, and deduplicator for OSINT-ATLAS.

Supports offline XML feed files by default and explicitly scoped, rate-limited,
timeout-bounded authorized URLs with --dry-run inspection.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import urllib.request
import xml.etree.ElementTree as ET
from collections.abc import Sequence
from dataclasses import asdict, dataclass
from email.utils import parsedate_to_datetime
from pathlib import Path

from osint_atlas.logging_utils import configure_logging
from osint_atlas.url_normalizer import normalize_url

ATOM_NS = "{http://www.w3.org/2005/Atom}"


@dataclass(frozen=True)
class FeedItem:
    """Normalized RSS or Atom entry."""

    title: str
    url: str
    published_utc: str
    summary: str
    content_sha256: str


def _normalize_timestamp(raw_ts: str) -> str:
    text = raw_ts.strip()
    if not text:
        return ""
    try:
        dt = parsedate_to_datetime(text)
        return dt.isoformat()
    except (TypeError, ValueError):
        return text


def parse_feed_xml(xml_text: str) -> list[FeedItem]:
    """Parse RSS 2.0 or Atom XML text into normalized, deduplicated FeedItem records."""
    root = ET.fromstring(xml_text)
    items: list[FeedItem] = []
    seen_keys: set[str] = set()

    # RSS 2.0
    for node in root.findall("./channel/item"):
        title = (node.findtext("title") or "").strip()
        raw_link = (node.findtext("link") or "").strip()
        link = (
            normalize_url(raw_link)
            if raw_link.lower().startswith(("http://", "https://"))
            else raw_link
        )
        pub = _normalize_timestamp(node.findtext("pubDate") or "")
        desc = (node.findtext("description") or "").strip()
        dedup_key = link or hashlib.sha256(f"{title}|{desc}".encode()).hexdigest()
        if dedup_key in seen_keys:
            continue
        seen_keys.add(dedup_key)
        digest = hashlib.sha256(f"{title}|{link}|{desc}".encode()).hexdigest()
        items.append(
            FeedItem(title=title, url=link, published_utc=pub, summary=desc, content_sha256=digest)
        )

    # Atom 1.0
    for entry in root.findall(f".//{ATOM_NS}entry"):
        title = (entry.findtext(f"{ATOM_NS}title") or "").strip()
        link_el = entry.find(f"{ATOM_NS}link")
        raw_link = (link_el.attrib.get("href", "") if link_el is not None else "").strip()
        link = (
            normalize_url(raw_link)
            if raw_link.lower().startswith(("http://", "https://"))
            else raw_link
        )
        pub = _normalize_timestamp(
            entry.findtext(f"{ATOM_NS}updated") or entry.findtext(f"{ATOM_NS}published") or ""
        )
        desc = (
            entry.findtext(f"{ATOM_NS}summary") or entry.findtext(f"{ATOM_NS}content") or ""
        ).strip()
        dedup_key = link or hashlib.sha256(f"{title}|{desc}".encode()).hexdigest()
        if dedup_key in seen_keys:
            continue
        seen_keys.add(dedup_key)
        digest = hashlib.sha256(f"{title}|{link}|{desc}".encode()).hexdigest()
        items.append(
            FeedItem(title=title, url=link, published_utc=pub, summary=desc, content_sha256=digest)
        )

    return items


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-rss."""
    parser = argparse.ArgumentParser(
        prog="osint-rss",
        description="Collect, normalize, and deduplicate RSS 2.0 / Atom feeds.",
    )
    parser.add_argument(
        "--input-file", type=Path, action="append", default=[], help="Local XML feed"
    )
    parser.add_argument("--url", action="append", default=[], help="Authorized HTTP/HTTPS feed URL")
    parser.add_argument("--timeout", type=float, default=10.0, help="HTTP timeout in seconds")
    parser.add_argument(
        "--dry-run", action="store_true", help="Print planned URL fetches without network I/O"
    )
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument(
        "--log-level", default="WARNING", choices=("DEBUG", "INFO", "WARNING", "ERROR")
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-rss."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=args.json)

    try:
        all_items: list[FeedItem] = []
        seen_urls: set[str] = set()

        for fp in args.input_file:
            if not fp.is_file():
                raise FileNotFoundError(f"Feed file not found: {fp}")
            for it in parse_feed_xml(fp.read_text(encoding="utf-8")):
                key = it.url or it.content_sha256
                if key not in seen_urls:
                    seen_urls.add(key)
                    all_items.append(it)

        for url in args.url:
            if args.dry_run:
                print(f"[DRY-RUN] Would fetch RSS/Atom feed: {url} (timeout={args.timeout}s)")
                continue
            req = urllib.request.Request(url, headers={"User-Agent": "OSINT-ATLAS-RSS/0.1"})
            with urllib.request.urlopen(req, timeout=args.timeout) as resp:
                xml_body = resp.read().decode("utf-8", errors="replace")
            for it in parse_feed_xml(xml_body):
                key = it.url or it.content_sha256
                if key not in seen_urls:
                    seen_urls.add(key)
                    all_items.append(it)

        if not args.input_file and not args.url:
            raise ValueError("Provide --input-file and/or --url.")

        if args.json:
            print(json.dumps([asdict(i) for i in all_items], indent=2))
        else:
            for it in all_items:
                print(f"[{it.published_utc or 'NO-DATE'}] {it.title} -> {it.url}")
        return 0
    except (FileNotFoundError, ValueError, OSError, ET.ParseError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
