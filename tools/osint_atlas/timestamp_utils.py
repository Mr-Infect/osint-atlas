"""Timestamp normalization utility converting heterogeneous formats to ISO 8601 UTC.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections.abc import Sequence
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

from osint_atlas.logging_utils import configure_logging

SLASH_DATE_RE = re.compile(r"^(\d{1,2})/(\d{1,2})/(\d{4})$")


def normalize_timestamp_utc(raw: str, date_order: str = "iso") -> str:
    """Convert ISO 8601, RFC 2822, Unix epoch, or explicit locale date into UTC ISO 8601.

    Raises:
        ValueError: If timestamp is invalid or ambiguous without explicit date_order (`dmy`/`mdy`).
    """
    text = raw.strip()
    if not text:
        raise ValueError("Empty timestamp string.")

    # Unix epoch seconds (10 digits) or milliseconds (13 digits)
    if re.fullmatch(r"\d{10}", text):
        return datetime.fromtimestamp(int(text), tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if re.fullmatch(r"\d{13}", text):
        return datetime.fromtimestamp(int(text) / 1000.0, tz=timezone.utc).strftime(
            "%Y-%m-%dT%H:%M:%SZ"
        )

    # Ambiguous DD/MM/YYYY vs MM/DD/YYYY handling
    slash_match = SLASH_DATE_RE.match(text)
    if slash_match:
        p1, p2, yr = int(slash_match.group(1)), int(slash_match.group(2)), int(slash_match.group(3))
        if date_order == "dmy":
            dt = datetime(yr, p2, p1, tzinfo=timezone.utc)
            return dt.strftime("%Y-%m-%dT%H:%M:%SZ")
        if date_order == "mdy":
            dt = datetime(yr, p1, p2, tzinfo=timezone.utc)
            return dt.strftime("%Y-%m-%dT%H:%M:%SZ")
        raise ValueError(
            f"Ambiguous slash date '{text}': specify --date-order dmy or mdy explicitly."
        )

    # ISO 8601
    iso_candidate = text[:-1] + "+00:00" if text.endswith("Z") else text
    try:
        dt = datetime.fromisoformat(iso_candidate)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    except ValueError:
        pass

    # RFC 2822 (HTTP / RSS pubDate)
    try:
        dt = parsedate_to_datetime(text)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    except (TypeError, ValueError):
        pass

    for fmt in ("%Y-%m-%d %H:%M:%S", "%d.%m.%Y", "%b %d, %Y"):
        try:
            dt = datetime.strptime(text, fmt).replace(tzinfo=timezone.utc)
            return dt.strftime("%Y-%m-%dT%H:%M:%SZ")
        except ValueError:
            continue

    raise ValueError(f"Unrecognized timestamp format: '{raw}'")


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-time."""
    parser = argparse.ArgumentParser(
        prog="osint-time",
        description="Normalize heterogeneous timestamps into UTC ISO 8601 (Z).",
    )
    parser.add_argument("timestamps", nargs="+", help="One or more timestamp strings")
    parser.add_argument(
        "--date-order",
        choices=("iso", "dmy", "mdy"),
        default="iso",
        help="Explicit ordering for slash dates DD/MM/YYYY vs MM/DD/YYYY",
    )
    parser.add_argument("--json", action="store_true")
    parser.add_argument(
        "--log-level", default="WARNING", choices=("DEBUG", "INFO", "WARNING", "ERROR")
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-time."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=args.json)

    try:
        out = [
            {"raw": ts, "utc": normalize_timestamp_utc(ts, date_order=args.date_order)}
            for ts in args.timestamps
        ]
        if args.json:
            print(json.dumps(out, indent=2))
        else:
            for item in out:
                print(item["utc"])
        return 0
    except ValueError as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
