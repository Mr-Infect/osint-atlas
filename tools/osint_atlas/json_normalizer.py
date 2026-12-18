"""JSON flattening and normalization utility for nested OSINT API payloads.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections.abc import Sequence
from pathlib import Path

from osint_atlas.logging_utils import configure_logging


def flatten_dict(obj: dict[str, object], prefix: str = "", sep: str = ".") -> dict[str, object]:
    """Recursively flatten nested dictionaries and join list primitives cleanly."""
    flat: dict[str, object] = {}
    for key, val in obj.items():
        new_key = f"{prefix}{sep}{key}" if prefix else str(key)
        if isinstance(val, dict):
            flat.update(flatten_dict(val, prefix=new_key, sep=sep))
        elif isinstance(val, list):
            if all(not isinstance(x, (dict, list)) for x in val):
                flat[new_key] = "; ".join(str(x) for x in val)
            else:
                flat[new_key] = json.dumps(val, ensure_ascii=False)
        else:
            flat[new_key] = val
    return flat


def extract_records(payload: object, record_path: str | None = None) -> list[dict[str, object]]:
    """Extract and flatten record objects from a JSON payload or JSONL list."""
    target = payload
    if record_path and isinstance(payload, dict):
        for seg in record_path.split("."):
            if isinstance(target, dict) and seg in target:
                target = target[seg]
            else:
                raise KeyError(f"Record path '{record_path}' missing segment '{seg}'")

    if isinstance(target, dict):
        return [flatten_dict(target)]
    if isinstance(target, list):
        out: list[dict[str, object]] = []
        for item in target:
            if isinstance(item, dict):
                out.append(flatten_dict(item))
            else:
                out.append({"value": item})
        return out
    raise ValueError("Resolved JSON payload is neither an object nor a list of records.")


def write_normalized_records(
    records: list[dict[str, object]], output_path: Path, fmt: str = "jsonl"
) -> None:
    """Persist flattened records as JSONL or CSV."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if fmt == "jsonl":
        lines = [json.dumps(r, ensure_ascii=False) for r in records]
        output_path.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")
        return

    fieldnames: list[str] = []
    seen: set[str] = set()
    for rec in records:
        for k in rec:
            if k not in seen:
                seen.add(k)
                fieldnames.append(k)

    with output_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for rec in records:
            writer.writerow({k: ("" if rec.get(k) is None else rec.get(k)) for k in fieldnames})


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-json-norm."""
    parser = argparse.ArgumentParser(
        prog="osint-json-norm",
        description="Flatten nested JSON/JSONL records into clean CSV or JSONL.",
    )
    parser.add_argument("input_path", type=Path, help="Input JSON or JSONL file")
    parser.add_argument(
        "--record-path", default=None, help="Dot path to record array (e.g. data.items)"
    )
    parser.add_argument("--format", choices=("jsonl", "csv"), default="jsonl")
    parser.add_argument("-o", "--output", type=Path, required=True)
    parser.add_argument(
        "--log-level", default="WARNING", choices=("DEBUG", "INFO", "WARNING", "ERROR")
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-json-norm."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level)

    try:
        if not args.input_path.is_file():
            raise FileNotFoundError(f"Input file not found: {args.input_path}")
        raw = args.input_path.read_text(encoding="utf-8").strip()
        if args.input_path.suffix == ".jsonl":
            records: list[dict[str, object]] = []
            for line in raw.splitlines():
                if line.strip():
                    records.extend(extract_records(json.loads(line), args.record_path))
        else:
            records = extract_records(json.loads(raw), args.record_path)
        write_normalized_records(records, args.output, fmt=args.format)
        print(f"Wrote {len(records)} flattened record(s) to {args.output}")
        return 0
    except (FileNotFoundError, KeyError, ValueError, OSError, json.JSONDecodeError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
