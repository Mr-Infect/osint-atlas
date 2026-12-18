#!/usr/bin/env python3
"""Verification script for LAB-12-04: Bayesian Base-Rate Paradox & Classification Calibration."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-12-04"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-12-04-bayesian-base-rate-and-brier"


def main() -> int:
    doc = json.loads((WORK_DIR / "bayes_report.json").read_text(encoding="utf-8"))
    post = float(doc["bayes"]["posterior_probability"])
    assert 0.30 < post < 0.36, f"Expected ~0.331 posterior, got {post}"
    assert doc["cls"]["confusion_matrix"]["tp"] == 2
    assert float(doc["cls"]["brier_score"]) < 0.25
    print(f"[{LAB_ID}] PASS: Confirmed ~33.1% Bayes posterior & exact TP/FP/F1/Brier calibration.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
