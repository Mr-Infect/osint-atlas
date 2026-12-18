import sys
from osint_atlas.specializations.workspaces import cti_match_sigma_and_score
def main() -> int:
    inds = [{"type": "domain", "value": "beacon.example.org"}, {"type": "ipv4_doc", "value": "198.51.100.44"}]
    logs = [
        {"host": "ws-01", "query_name": "docs.python.org", "process_name": "chrome.exe"},
        {"host": "ws-02", "query_name": "beacon.example.org", "process_name": "updater.exe"},
    ]
    res = cti_match_sigma_and_score(inds, logs)
    assert res["hit_count"] == 1 and res["sigma_hits"][0]["log_index"] == 1
    print("CTI-LAB-04 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
