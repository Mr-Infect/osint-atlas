#!/usr/bin/env python3
"""Setup script for LAB-13-03: Structured Fixture Extraction & Canonical Schema Validation."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-13-03"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-13-03-structured-html-xml-schema-validation"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    from osint_atlas.intel_schema import normalize_to_unified_record
    raw = {"record_id": "R-01", "record_type": "domain", "source_id": "rss_local", "acquired_utc": "2026-12-01T12:00:00Z", "original_value": "  C2-MIRROR.TEST. ", "evidence_ref": "EV-1"}
    norm = normalize_to_unified_record(raw)
    (WORK_DIR / "normalized_record.json").write_text(json.dumps(norm, indent=2), encoding="utf-8")
    print(f"[{LAB_ID}] Normalized & schema-validated record at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
