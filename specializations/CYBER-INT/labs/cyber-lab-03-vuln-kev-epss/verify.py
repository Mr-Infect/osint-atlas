import sys
from osint_atlas.specializations.workspaces import cyber_prioritize_vulnerability
def main() -> int:
    kev = cyber_prioritize_vulnerability(cvss_base=7.2, epss_prob=0.80, in_cisa_kev=True, asset_criticality="critical")
    low = cyber_prioritize_vulnerability(cvss_base=8.8, epss_prob=0.01, in_cisa_kev=False, asset_criticality="low")
    assert kev["composite_priority_score"] > low["composite_priority_score"] and low["remediation_tier"] == "P3_ROUTINE"
    print("CYBER-LAB-03 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
