import sys
from osint_atlas.specializations.workspaces import cyber_prioritize_vulnerability
def main() -> int:
    p1 = cyber_prioritize_vulnerability(cvss_base=9.8, epss_prob=0.92, in_cisa_kev=True, asset_criticality="critical")
    p2 = cyber_prioritize_vulnerability(cvss_base=7.5, epss_prob=0.05, in_cisa_kev=False, asset_criticality="low")
    assert p1["remediation_tier"] == "P1_IMMEDIATE" and p1["composite_priority_score"] > p2["composite_priority_score"]
    print("CTI-LAB-03 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
