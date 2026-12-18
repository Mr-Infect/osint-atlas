"""Automated verifier for LAB-09-03."""
from __future__ import annotations
import json
from pathlib import Path
from osint_atlas.financial_analyzer import analyze_financial_statements

REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-09-03"

def main() -> int:
    rows = json.loads((WORK_DIR / "synthetic_financials.json").read_text("utf-8"))["periods"]
    res = analyze_financial_statements(rows)
    periods = res["periods"]  # type: ignore[index]
    assert periods[0]["risk_indicators"] == []
    assert periods[1]["current_ratio"] == 0.9
    assert periods[1]["debt_to_equity"] == 3.0
    assert len(periods[1]["risk_indicators"]) >= 4
    print("[PASS] LAB-09-03 checks succeeded.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
