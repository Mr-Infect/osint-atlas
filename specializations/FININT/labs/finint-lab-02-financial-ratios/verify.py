import sys
from osint_atlas.specializations.workspaces import finint_analyze_ratios_and_sanctions
def main() -> int:
    r = finint_analyze_ratios_and_sanctions(current_assets=120000, current_liabilities=200000, total_debt=450000, total_equity=150000, net_income=15000, revenue=500000, candidate_name="Acme Co", watchlist=[])
    assert r["current_ratio"] == 0.6 and r["debt_to_equity"] == 3.0 and r["net_margin_pct"] == 3.0
    print("FININT-LAB-02 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
