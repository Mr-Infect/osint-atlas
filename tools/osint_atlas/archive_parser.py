"""Web archive metadata parser for Wayback CDX, Common Crawl CDXJ, and ISO 28500 WARC files.

Operates purely on local captured files without external network dependencies.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from dataclasses import asdict, dataclass, field
from pathlib import Path

from osint_atlas.logging_utils import configure_logging


@dataclass(frozen=True)
class ArchiveSnapshot:
    """Single historical capture metadata record."""

    timestamp: str
    url: str
    status: str
    mime: str
    digest: str


@dataclass
class ArchiveSummary:
    """Historical transition summary over CDX/CDXJ records."""

    total_captures: int
    unique_digests: int
    status_transitions: list[str] = field(default_factory=list)
    captures: list[ArchiveSnapshot] = field(default_factory=list)


def parse_cdx_file(path: Path) -> ArchiveSummary:
    """Parse Wayback CDX JSON array format or Common Crawl CDXJ lines."""
    if not path.is_file():
        raise FileNotFoundError(f"CDX/CDXJ file not found: {path}")

    raw = path.read_text(encoding="utf-8").strip()
    captures: list[ArchiveSnapshot] = []

    if raw.startswith("["):
        rows = json.loads(raw)
        if not rows or not isinstance(rows[0], list):
            raise ValueError("Expected Wayback CDX JSON array-of-arrays format.")
        header = [str(col) for col in rows[0]]
        for row in rows[1:]:
            rec = dict(zip(header, row, strict=False))
            captures.append(
                ArchiveSnapshot(
                    timestamp=str(rec.get("timestamp", "")),
                    url=str(rec.get("original", rec.get("url", ""))),
                    status=str(rec.get("statuscode", rec.get("status", ""))),
                    mime=str(rec.get("mimetype", rec.get("mime", ""))),
                    digest=str(rec.get("digest", "")),
                )
            )
    else:
        for line_no, line in enumerate(raw.splitlines(), start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split(None, 2)
            if len(parts) < 3 or not parts[2].startswith("{"):
                raise ValueError(f"Invalid CDXJ record on line {line_no}")
            meta = json.loads(parts[2])
            captures.append(
                ArchiveSnapshot(
                    timestamp=parts[1],
                    url=str(meta.get("url", "")),
                    status=str(meta.get("status", "")),
                    mime=str(meta.get("mime", "")),
                    digest=str(meta.get("digest", "")),
                )
            )

    captures.sort(key=lambda c: c.timestamp)
    digests = {c.digest for c in captures if c.digest}
    transitions: list[str] = []
    prev_status: str | None = None
    for cap in captures:
        if cap.status != prev_status:
            transitions.append(f"{cap.timestamp}:{cap.status}")
            prev_status = cap.status

    return ArchiveSummary(
        total_captures=len(captures),
        unique_digests=len(digests),
        status_transitions=transitions,
        captures=captures,
    )


def parse_warc_file(path: Path) -> list[dict[str, str]]:
    """Parse an uncompressed ISO 28500 WARC file into header record summaries."""
    if not path.is_file():
        raise FileNotFoundError(f"WARC file not found: {path}")

    raw_bytes = path.read_bytes()
    text = raw_bytes.decode("utf-8", errors="replace")
    records: list[dict[str, str]] = []

    blocks = text.split("WARC/1.")
    for block in blocks:
        block = block.strip()
        if not block:
            continue
        lines = block.splitlines()
        meta: dict[str, str] = {"warc_version": f"1.{lines[0].strip()}"}
        for line in lines[1:]:
            if not line.strip():
                break
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
        if "WARC-Type" in meta:
            records.append(
                {
                    "type": meta.get("WARC-Type", ""),
                    "target_uri": meta.get("WARC-Target-URI", ""),
                    "date": meta.get("WARC-Date", ""),
                    "record_id": meta.get("WARC-Record-ID", ""),
                    "content_length": meta.get("Content-Length", ""),
                }
            )
    if not records:
        raise ValueError(f"No valid WARC/1.x records found in {path}")
    return records


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-archive."""
    parser = argparse.ArgumentParser(
        prog="osint-archive",
        description="Parse Wayback CDX, Common Crawl CDXJ, and ISO 28500 WARC metadata.",
    )
    sub = parser.add_subparsers(dest="mode", required=True)
    cdx_p = sub.add_parser("cdx", help="Analyze CDX JSON or CDXJ index file")
    cdx_p.add_argument("path", type=Path)
    warc_p = sub.add_parser("warc", help="Inspect ISO 28500 WARC capture records")
    warc_p.add_argument("path", type=Path)
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument(
        "--log-level", default="WARNING", choices=("DEBUG", "INFO", "WARNING", "ERROR")
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-archive."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=args.json)

    try:
        if args.mode == "cdx":
            summary = parse_cdx_file(args.path)
            if args.json:
                print(json.dumps(asdict(summary), indent=2))
            else:
                print(
                    f"Captures: {summary.total_captures} | "
                    f"Unique Digests: {summary.unique_digests} | "
                    f"Transitions: {' -> '.join(summary.status_transitions)}"
                )
                for cap in summary.captures:
                    print(f"  {cap.timestamp} [{cap.status}] {cap.url} (digest={cap.digest})")
            return 0

        warc_recs = parse_warc_file(args.path)
        if args.json:
            print(json.dumps(warc_recs, indent=2))
        else:
            for rec in warc_recs:
                print(
                    f"[{rec['type']}] {rec['date']} {rec['target_uri']} "
                    f"({rec['content_length']} bytes)"
                )
        return 0
    except (FileNotFoundError, ValueError, OSError, json.JSONDecodeError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
