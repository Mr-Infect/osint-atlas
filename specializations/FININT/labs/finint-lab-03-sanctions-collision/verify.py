import sys
from osint_atlas.specializations.workspaces import finint_analyze_ratios_and_sanctions
def main() -> int:
    r = finint_analyze_ratios_and_sanctions(current_assets=100, current_liabilities=50, total_debt=10, total_equity=90, net_income=10, revenue=100, candidate_name="Meridian Freight Ltd", watchlist=["Meridian Freight International", "Unrelated Beta Corp"])
    assert len(r["potential_watchlist_hits"]) == 1 and "manual" in r["advisory"].lower()
    print("FININT-LAB-03 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
