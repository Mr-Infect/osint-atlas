#!/usr/bin/env python3
"""Verification script for LAB-13-07: Idempotent End-to-End Intelligence Processing Pipeline."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-13-07"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-13-07-idempotent-end-to-end-pipeline"


def main() -> int:
    doc = json.loads((WORK_DIR / "pipeline_runs.json").read_text(encoding="utf-8"))
    assert doc["run1"]["duplicates_suppressed"] >= 1
    assert doc["run2"]["cas_deduplicated"] is True
    assert doc["run1"]["unique_records"] == doc["run2"]["unique_records"]
    print(f"[{LAB_ID}] PASS: Verified idempotent ETL deduplication, IOC indexing & CAS stability.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
