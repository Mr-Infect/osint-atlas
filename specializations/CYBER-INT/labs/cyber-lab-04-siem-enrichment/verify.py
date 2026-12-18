import sys
from osint_atlas.specializations.workspaces import cti_match_sigma_and_score
def main() -> int:
    res = cti_match_sigma_and_score([{"type": "domain", "value": "shadow.example.org"}], [{"query_name": "shadow.example.org", "src": "192.0.2.5"}])
    assert res["hit_count"] == 1
    print("CYBER-LAB-04 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
