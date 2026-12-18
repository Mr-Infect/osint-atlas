"""Automated verification script for Lab 01-01."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-01-01"
SCORER_PATH = REPO_ROOT / "01-intelligence-fundamentals" / "scripts" / "ach_scorer.py"

spec = importlib.util.spec_from_file_location("ach_scorer", SCORER_PATH)
assert spec and spec.loader
ach_scorer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ach_scorer)


def main() -> int:
    feed_path = WORK_DIR / "evidence-feed.json"
    matrix_path = WORK_DIR / "ach-matrix.json"
    assert feed_path.is_file() and matrix_path.is_file(), "Run setup_lab.py first."

    feed = json.loads(feed_path.read_text(encoding="utf-8"))
    origins = [item["origin_ref"] for item in feed["items"]]
    assert origins.count("paste-2026-12-01") == 2, "Expected circular reporting origin check."

    matrix = json.loads(matrix_path.read_text(encoding="utf-8"))
    result = ach_scorer.evaluate_ach_matrix(matrix)
    top = result["ranked_hypotheses"][0]
    assert top["hypothesis_id"] == "H2", f"Expected H2 to win, got {top}"
    assert top["inconsistency_penalty"] == 0.0

    diag_map = {item["id"]: item["diagnostic"] for item in result["evidence_diagnostics"]}
    assert diag_map["E-02"] is False, "E-02 must be flagged NON-DIAGNOSTIC"
    assert diag_map["E-04"] is True, "E-04 must be flagged DIAGNOSTIC"

    print("[PASS] Lab 01-01 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
