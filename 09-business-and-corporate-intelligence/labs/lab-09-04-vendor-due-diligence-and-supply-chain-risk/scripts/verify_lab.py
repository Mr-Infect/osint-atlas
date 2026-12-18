"""Automated verifier for LAB-09-04."""
from __future__ import annotations
import json
from pathlib import Path
from osint_atlas.corp_dd_report import generate_due_diligence_report

REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-09-04"

def main() -> int:
    rep = generate_due_diligence_report(
        entities=json.loads((WORK_DIR / "synthetic_corporates.json").read_text("utf-8"))["entities"],
        ownership_edges=json.loads((WORK_DIR / "synthetic_ownership.json").read_text("utf-8"))["edges"],
        financial_periods=json.loads((WORK_DIR / "synthetic_financials.json").read_text("utf-8"))["periods"],
        sanctions=json.loads((WORK_DIR / "synthetic_sanctions.json").read_text("utf-8"))["watchlist"],
        target_name="Target Operating Vendor",
    )
    sanc = rep["sanctions_adjudication"]
    assert sanc["corroborated_hits"] == []  # type: ignore[index]
    assert len(sanc["cleared_name_collisions"]) >= 1  # type: ignore[index, arg-type]
    assert rep["overall_triage"] == "ELEVATED_REVIEW"
    print("[PASS] LAB-09-04 checks succeeded.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
