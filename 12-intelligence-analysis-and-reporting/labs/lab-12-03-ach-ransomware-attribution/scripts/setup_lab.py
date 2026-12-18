#!/usr/bin/env python3
"""Setup script for LAB-12-03: Analysis of Competing Hypotheses (ACH) Attribution Matrix."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-12-03"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-12-03-ach-ransomware-attribution"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    from osint_atlas.ach_engine import evaluate_ach_matrix, render_ach_markdown
    case = json.loads((REPO_ROOT / "12-intelligence-analysis-and-reporting" / "datasets" / "m12_ach_case.json").read_text(encoding="utf-8"))
    res = evaluate_ach_matrix(case)
    (WORK_DIR / "ach_result.json").write_text(json.dumps(res, indent=2), encoding="utf-8")
    (WORK_DIR / "ach_matrix.md").write_text(render_ach_markdown(res), encoding="utf-8")
    print(f"[{LAB_ID}] Executed ACH falsification matrix at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
