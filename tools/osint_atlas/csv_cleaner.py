"""Streaming CSV cleaner and conflict-aware deduplicator for OSINT-ATLAS.

Handles UTF-8 BOM, Latin-1 fallback decoding, whitespace/Unicode NFC cleanup,
null standardization, and duplicate-key conflict auditing without silent loss.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import unicodedata
from collections.abc import Sequence
from dataclasses import asdict, dataclass, field
from pathlib import Path

from osint_atlas.logging_utils import configure_logging

NULL_TOKENS = {"", "na", "n/a", "null", "none", "-", "unknown"}


@dataclass
class CsvCleanReport:
    """Summary metrics from streaming CSV normalization and deduplication."""

    input_path: str
    output_path: str
    rows_read: int = 0
    rows_written: int = 0
    duplicates_collapsed: int = 0
    conflicts_detected: int = 0
    encoding_used: str = "utf-8-sig"
    conflict_samples: list[dict[str, object]] = field(default_factory=list)


def _clean_cell(value: str) -> str:
    text = unicodedata.normalize("NFC", value).replace("\u00a0", " ").strip()
    text = " ".join(text.split())
    if text.lower() in NULL_TOKENS:
        return ""
    return text


def clean_csv_file(
    input_path: Path,
    output_path: Path,
    dedup_key: str | None = None,
) -> CsvCleanReport:
    """Clean and optionally deduplicate a CSV file in a memory-efficient pass."""
    if not input_path.is_file():
        raise FileNotFoundError(f"CSV input not found: {input_path}")

    encoding = "utf-8-sig"
    try:
        input_path.read_bytes().decode(encoding)
    except UnicodeDecodeError:
        encoding = "cp1252"

    report = CsvCleanReport(
        input_path=str(input_path),
        output_path=str(output_path),
        encoding_used=encoding,
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with input_path.open("r", encoding=encoding, errors="replace", newline="") as infile:
        reader = csv.DictReader(infile)
        if not reader.fieldnames:
            raise ValueError(f"CSV missing header row: {input_path}")
        clean_fields = [_clean_cell(f) for f in reader.fieldnames]
        if dedup_key and dedup_key not in clean_fields:
            raise ValueError(f"Dedup key '{dedup_key}' not in columns {clean_fields}")

        seen_rows: dict[str, dict[str, str]] = {}
        ordered_keys: list[str] = []

        for raw_row in reader:
            report.rows_read += 1
            cleaned = {
                clean_fields[i]: _clean_cell(raw_row.get(orig_col) or "")
                for i, orig_col in enumerate(reader.fieldnames)
            }
            if dedup_key:
                key_val = cleaned[dedup_key]
                if not key_val:
                    key_val = f"__row_{report.rows_read}"
                if key_val in seen_rows:
                    report.duplicates_collapsed += 1
                    prev = seen_rows[key_val]
                    diffs = {
                        k: (prev[k], cleaned[k])
                        for k in clean_fields
                        if prev[k] and cleaned[k] and prev[k] != cleaned[k]
                    }
                    if diffs:
                        report.conflicts_detected += 1
                        if len(report.conflict_samples) < 10:
                            report.conflict_samples.append({dedup_key: key_val, "diffs": diffs})
                    # Fill blanks without discarding prior non-empty values
                    for k in clean_fields:
                        if not prev[k] and cleaned[k]:
                            prev[k] = cleaned[k]
                    continue
                seen_rows[key_val] = cleaned
                ordered_keys.append(key_val)
            else:
                ordered_keys.append(str(report.rows_read))
                seen_rows[str(report.rows_read)] = cleaned

    with output_path.open("w", encoding="utf-8", newline="") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=clean_fields)
        writer.writeheader()
        for k in ordered_keys:
            writer.writerow(seen_rows[k])
            report.rows_written += 1

    return report


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-csv-clean."""
    parser = argparse.ArgumentParser(
        prog="osint-csv-clean",
        description="Clean UTF-8/BOM/null CSV issues and audit duplicate key conflicts.",
    )
    parser.add_argument("input_path", type=Path)
    parser.add_argument("-o", "--output", type=Path, required=True)
    parser.add_argument("--dedup-key", default=None, help="Column name to deduplicate on")
    parser.add_argument("--json", action="store_true", help="Emit JSON audit report")
    parser.add_argument(
        "--log-level", default="WARNING", choices=("DEBUG", "INFO", "WARNING", "ERROR")
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-csv-clean."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=args.json)

    try:
        rep = clean_csv_file(args.input_path, args.output, dedup_key=args.dedup_key)
        if args.json:
            print(json.dumps(asdict(rep), indent=2))
        else:
            print(
                f"Cleaned {rep.rows_read} -> {rep.rows_written} rows "
                f"(dups={rep.duplicates_collapsed}, conflicts={rep.conflicts_detected}, "
                f"encoding={rep.encoding_used})"
            )
        return 0
    except (FileNotFoundError, ValueError, OSError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
