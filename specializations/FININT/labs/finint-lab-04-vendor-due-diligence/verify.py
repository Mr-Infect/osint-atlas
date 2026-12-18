import sys
from osint_atlas.specializations.competency import score_portfolio_rubric
def main() -> int:
    pts, band = score_portfolio_rubric({"intelligence_planning": 9, "technical_methodology": 14, "tool_selection": 9, "evidence_integrity": 9, "implementation_quality": 14, "analytical_reasoning": 14, "validation_and_uncertainty": 9, "professional_reporting": 9, "reproducibility": 5})
    assert pts == 92 and "Advanced" in band
    print("FININT-LAB-04 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
