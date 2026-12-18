"""Unified Intelligence Record Schema validator & canonical normalizer (`Local processing`).

Enforces canonical record contracts (`record_id`, `record_type`, `source_id`, `acquired_utc`,
`observed_utc`, `original_value`, `normalized_value`, `evidence_ref`, `provenance`,
`validation_status`, `confidence`, `classification`, `schema_version`) without mutating
original raw observations.
MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import ipaddress
import json
import sys
import unicodedata
from collections.abc import Sequence
from pathlib import Path

from jsonschema import Draft202012Validator  # type: ignore[import-untyped]

from osint_atlas.logging_utils import configure_logging
from osint_atlas.timeline_reconstructor import normalize_to_utc

UNIFIED_RECORD_SCHEMA: dict[str, object] = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "additionalProperties": True,
    "required": [
        "record_id",
        "record_type",
        "source_id",
        "acquired_utc",
        "observed_utc",
        "original_value",
        "normalized_value",
        "evidence_ref",
        "provenance",
        "validation_status",
        "confidence",
        "classification",
        "schema_version",
    ],
    "properties": {
        "record_id": {"type": "string", "minLength": 1},
        "record_type": {"type": "string", "minLength": 1},
        "source_id": {"type": "string", "minLength": 1},
        "acquired_utc": {"type": "string", "minLength": 10},
        "observed_utc": {"type": "string", "minLength": 10},
        "original_value": {"type": "string"},
        "normalized_value": {"type": "string"},
        "evidence_ref": {"type": "string", "minLength": 1},
        "provenance": {"type": "object"},
        "validation_status": {"enum": ["raw", "validated", "rejected", "human_review"]},
        "confidence": {"enum": ["low", "moderate", "high"]},
        "classification": {
            "enum": ["TLP:CLEAR", "TLP:GREEN", "TLP:AMBER", "TLP:AMBER+STRICT", "TLP:RED"]
        },
        "schema_version": {"type": "string", "pattern": r"^\d+\.\d+\.\d+$"},
    },
}


def canonicalize_value(val: str, kind: str = "text") -> str:
    """Apply lossless-provenance NFKC Unicode and type-specific canonicalization."""
    cleaned = " ".join(unicodedata.normalize("NFKC", val).strip().split())
    if kind == "domain":
        return cleaned.lower().rstrip(".")
    if kind == "ip":
        return str(ipaddress.ip_address(cleaned))
    if kind == "timestamp":
        return normalize_to_utc(cleaned)
    return cleaned


def validate_intelligence_record(record: dict[str, object]) -> list[str]:
    """Validate record contract against UNIFIED_RECORD_SCHEMA and UTC timestamps."""
    v = Draft202012Validator(UNIFIED_RECORD_SCHEMA)
    errors = [
        f"{'.'.join(str(p) for p in e.path) or '<root>'}: {e.message}"
        for e in v.iter_errors(record)
    ]
    for tf in ("acquired_utc", "observed_utc"):
        raw = record.get(tf)
        if isinstance(raw, str):
            try:
                normalize_to_utc(raw)
            except ValueError as exc:
                errors.append(f"{tf}: {exc}")
    return errors


def normalize_to_unified_record(raw: dict[str, object]) -> dict[str, object]:
    """Build and validate a standardized intelligence record keeping verbatim original_value."""
    orig = str(raw.get("original_value", ""))
    kind = str(raw.get("record_type", "text"))
    norm = canonicalize_value(orig, kind=kind)
    rec: dict[str, object] = {
        "record_id": str(raw["record_id"]),
        "record_type": kind,
        "source_id": str(raw["source_id"]),
        "acquired_utc": normalize_to_utc(str(raw["acquired_utc"])),
        "observed_utc": normalize_to_utc(str(raw.get("observed_utc") or raw["acquired_utc"])),
        "original_value": orig,
        "normalized_value": norm,
        "evidence_ref": str(raw["evidence_ref"]),
        "provenance": raw.get("provenance", {"pipeline": "osint-schema-check"}),
        "validation_status": str(raw.get("validation_status", "validated")),
        "confidence": str(raw.get("confidence", "moderate")),
        "classification": str(raw.get("classification", "TLP:GREEN")),
        "schema_version": str(raw.get("schema_version", "1.0.0")),
    }
    errs = validate_intelligence_record(rec)
    if errs:
        raise ValueError(f"Record normalization validation failed: {errs}")
    return rec


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-schema-check."""
    p = argparse.ArgumentParser(
        prog="osint-schema-check",
        description="Validate & normalize OSINT-ATLAS unified intelligence records offline.",
    )
    p.add_argument("input", help="JSON file containing a record or list of records")
    p.add_argument("-o", "--output", default=None)
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-schema-check."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        raw = json.loads(Path(args.input).read_text(encoding="utf-8"))
        rows = raw if isinstance(raw, list) else raw.get("records", [raw])
        normalized = [normalize_to_unified_record(r) for r in rows if isinstance(r, dict)]
        out = json.dumps({"valid_count": len(normalized), "records": normalized}, indent=2)
        if args.output:
            Path(args.output).write_text(out + "\n", encoding="utf-8")
        else:
            print(out)
        return 0
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        logger.error("Schema validation failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
