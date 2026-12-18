#!/usr/bin/env python3
"""Verification script for LAB-13-03: Structured Fixture Extraction & Canonical Schema Validation."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-13-03"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-13-03-structured-html-xml-schema-validation"


def main() -> int:
    rec = json.loads((WORK_DIR / "normalized_record.json").read_text(encoding="utf-8"))
    assert rec["original_value"] == "  C2-MIRROR.TEST. "
    assert rec["normalized_value"] == "c2-mirror.test"
    assert rec["schema_version"] == "1.0.0"
    print(f"[{LAB_ID}] PASS: Original value retained alongside canonical lowercase normalized_value.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
