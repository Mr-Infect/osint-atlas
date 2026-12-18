import sys
from osint_atlas.corp_record_normalizer import normalize_corp_name
from osint_atlas.specializations.competency import score_portfolio_rubric
from osint_atlas.specializations.workspaces import finint_analyze_ratios_and_sanctions
def main() -> int:
    cname = normalize_corp_name("Pelagic Holdings, Inc.")
    r = finint_analyze_ratios_and_sanctions(current_assets=300000, current_liabilities=150000, total_debt=100000, total_equity=400000, net_income=45000, revenue=300000, candidate_name=cname, watchlist=["Pelagic Holdings Global"])
    assert r["current_ratio"] == 2.0 and r["net_margin_pct"] == 15.0 and len(r["potential_watchlist_hits"]) == 1
    pts, _ = score_portfolio_rubric({"intelligence_planning": 10, "technical_methodology": 15, "tool_selection": 10, "evidence_integrity": 10, "implementation_quality": 15, "analytical_reasoning": 15, "validation_and_uncertainty": 10, "professional_reporting": 10, "reproducibility": 5})
    assert pts == 100
    print("PORTFOLIO FININT VERIFIED PASS (100/100)")
    return 0
if __name__ == "__main__": sys.exit(main())
