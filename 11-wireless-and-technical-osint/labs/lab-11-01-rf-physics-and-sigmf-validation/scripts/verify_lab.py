#!/usr/bin/env python3
"""Verification script for LAB-11-01: RF Physics and SigMF IQ Archive Integrity Validation."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-11-01"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-11-01-rf-physics-and-sigmf-validation"


def main() -> int:
    from osint_atlas.iq_sigmf_analyzer import analyze_sigmf
    summary = json.loads((WORK_DIR / "iq_summary.json").read_text(encoding="utf-8"))
    assert summary["sha512_verified"] is True and summary["datatype"] == "cf32_le"
    assert abs(float(summary["dc_offset_i"])) < 0.05 and abs(float(summary["dc_offset_q"])) < 0.05
    assert summary["annotations_count"] == 2
    fresh = analyze_sigmf(WORK_DIR / "lab1101_capture.sigmf-meta")
    assert fresh["samples_analyzed"] == 2048
    print(f"[{LAB_ID}] PASS: Validated SigMF SHA-512 checksum, cf32_le framing, and IQ balance.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
