import sys
from osint_atlas.specializations.workspaces import cyber_prioritize_vulnerability
def main() -> int:
    assert cyber_prioritize_vulnerability(cvss_base=7.5, epss_prob=0.9, in_cisa_kev=True, asset_criticality="high")["remediation_tier"] == "P1_IMMEDIATE"
    print("CYBER-LAB-01 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
