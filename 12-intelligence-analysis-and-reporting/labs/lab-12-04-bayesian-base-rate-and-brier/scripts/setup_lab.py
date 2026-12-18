#!/usr/bin/env python3
"""Setup script for LAB-12-04: Bayesian Base-Rate Paradox & Classification Calibration."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-12-04"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-12-04-bayesian-base-rate-and-brier"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    from osint_atlas.bayesian_analyzer import bayes_update, evaluate_classification
    ds = json.loads((REPO_ROOT / "12-intelligence-analysis-and-reporting" / "datasets" / "m12_bayes.json").read_text(encoding="utf-8"))
    b_res = bayes_update(prior=ds["prior"], sensitivity=ds["sensitivity"], false_positive_rate=ds["fpr"])
    c_res = evaluate_classification(ds["predictions"], ds["ground_truth"], forecast_probs=ds["probs"])
    (WORK_DIR / "bayes_report.json").write_text(json.dumps({"bayes": b_res, "cls": c_res}, indent=2), encoding="utf-8")
    print(f"[{LAB_ID}] Generated Bayesian posterior & confusion matrix at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
