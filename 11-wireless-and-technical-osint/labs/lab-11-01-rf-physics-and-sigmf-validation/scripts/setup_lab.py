#!/usr/bin/env python3
"""Setup script for LAB-11-01: RF Physics and SigMF IQ Archive Integrity Validation."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-11-01"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-11-01-rf-physics-and-sigmf-validation"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    from osint_atlas.rf_waveform_gen import generate_synthetic_sigmf
    from osint_atlas.iq_sigmf_analyzer import analyze_sigmf
    generate_synthetic_sigmf(WORK_DIR, stem="lab1101_capture", num_samples=2048, seed=1101)
    summary = analyze_sigmf(WORK_DIR / "lab1101_capture.sigmf-meta")
    (WORK_DIR / "iq_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"[{LAB_ID}] Generated & inspected SigMF capture at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
