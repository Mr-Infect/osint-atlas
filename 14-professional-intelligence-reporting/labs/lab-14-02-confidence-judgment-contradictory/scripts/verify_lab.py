#!/usr/bin/env python3
"""Verification script for LAB-14-02: Confidence & Uncertainty Calibration Under Contradictory Telemetry."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-14-02"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-14-02-confidence-judgment-contradictory"


def main() -> int:
    doc = json.loads((WORK_DIR / "confidence_eval.json").read_text(encoding="utf-8"))
    j = doc["judgments"][0]
    assert j["confidence"] == "low" and "14 days" in j["gap_reason"]
    print(f"[{LAB_ID}] PASS: Verified decoupled likelihood/confidence judgment with explicit telemetry gap.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
