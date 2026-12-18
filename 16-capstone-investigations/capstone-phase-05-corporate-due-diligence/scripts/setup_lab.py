#!/usr/bin/env python3
"""Setup script for CAP-P5-01 Corporate Due Diligence Capstone."""

from __future__ import annotations

import json
from pathlib import Path
from osint_atlas.corp_dd_report import generate_due_diligence_report

CAP_ID = "CAP-P5-01"
REPO_ROOT = Path(__file__).resolve().parents[3]
WORK_DIR = REPO_ROOT / "lab-work" / "capstone-phase-05-corporate-due-diligence"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    pkt = json.loads((REPO_ROOT / "16-capstone-investigations" / "capstone-phase-05-corporate-due-diligence" / "datasets" / "corporate_case_packet.json").read_text(encoding="utf-8"))
    report = generate_due_diligence_report(
        entities=pkt["entities"],
        ownership_edges=pkt["ownership_edges"],
        financial_periods=pkt["financial_periods"],
        sanctions=pkt["sanctions"],
        target_name="Meridian Infrastructure Group Limited",
    )
    report["procurement_context"] = pkt["ocds_procurement_notice"]
    (WORK_DIR / "cap_p5_01_scorecard.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"[{CAP_ID}] Generated corporate due diligence scorecard at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
