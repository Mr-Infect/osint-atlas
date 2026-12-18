#!/usr/bin/env python3
"""Verification script for LAB-12-02: Source Reliability, Circular Reporting & Contradictory Claims."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-12-02"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-12-02-source-reliability-circular-reporting"


def main() -> int:
    res = json.loads((WORK_DIR / "source_eval.json").read_text(encoding="utf-8"))
    assert res["total_items"] == 5 and res["independent_root_count"] == 3
    assert "anon_paste_W" in res["circular_reporting_clusters"]
    assert (WORK_DIR / "worksheet.md").is_file()
    print(f"[{LAB_ID}] PASS: Collapsed 3 circular mirrors cleanly and generated Admiralty worksheet.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
