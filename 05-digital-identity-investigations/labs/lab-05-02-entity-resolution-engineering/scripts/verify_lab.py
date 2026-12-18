"""Automated verification script for LAB-05-02."""

from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path

from osint_atlas.entity_resolver import resolve_csv_records
from osint_atlas.linkage_evaluator import evaluate_predictions

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-05-02"


def main() -> int:
    blind_csv = WORK_DIR / "records_blind.csv"
    gt_json = WORK_DIR / "dataset" / "ground_truth_links.json"
    assert blind_csv.is_file() and gt_json.is_file(), "Run setup_lab.py first."

    strict_hits = resolve_csv_records(blind_csv, auto_threshold=0.72, review_threshold=0.55)
    strict_path = WORK_DIR / "pred-072.json"
    strict_path.write_text(
        json.dumps({"links": [asdict(c) for c in strict_hits]}), encoding="utf-8"
    )

    ev_strict = evaluate_predictions(strict_path, gt_json, include_review=False)
    ev_review = evaluate_predictions(strict_path, gt_json, include_review=True)

    assert ev_strict.precision >= 0.85, f"Precision too low: {ev_strict}"
    assert ev_strict.recall >= 0.85, f"Recall too low: {ev_strict}"
    assert ev_strict.f1_score >= 0.85, f"F1 too low: {ev_strict}"
    assert ev_review.precision <= ev_strict.precision

    (WORK_DIR / "eval-summary.json").write_text(
        json.dumps({"strict": asdict(ev_strict), "with_review": asdict(ev_review)}, indent=2),
        encoding="utf-8",
    )
    print("[PASS] LAB-05-02 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
