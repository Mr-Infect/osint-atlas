#!/usr/bin/env python3
"""Verification script for CAP-P5-01 Corporate Due Diligence Capstone."""

from __future__ import annotations

import json
from pathlib import Path

CAP_ID = "CAP-P5-01"
REPO_ROOT = Path(__file__).resolve().parents[3]
WORK_DIR = REPO_ROOT / "lab-work" / "capstone-phase-05-corporate-due-diligence"


def main() -> int:
    rep = json.loads((WORK_DIR / "cap_p5_01_scorecard.json").read_text(encoding="utf-8"))
    assert rep["overall_triage"] == "ELEVATED_REVIEW"
    ubo = rep["ownership_summary"]
    stakeholders = {x["owner"]: x["effective_pct"] for x in ubo["all_ultimate_stakeholders"]}
    assert abs(float(stakeholders["Elena Vance (Synth)"]) - 32.0) < 0.01
    assert abs(float(ubo["aggregate_sanctioned_equity_pct"]) - 48.0) < 0.01
    assert len(ubo["cycles_detected"]) >= 1
    fin = rep["financial_summary"]["periods"][0]
    assert len(fin["risk_indicators"]) >= 4
    sanc = rep["sanctions_adjudication"]
    assert len(sanc["cleared_name_collisions"]) == 1
    assert rep["procurement_context"]["single_bidder"] is True
    print(f"[{CAP_ID}] PASS: Verified UBO math, cycle check, financial warnings & sanctions triage.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
