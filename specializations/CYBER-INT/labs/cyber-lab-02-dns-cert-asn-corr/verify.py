import sys
from osint_atlas.infra_graph import build_infra_graph
def main() -> int:
    g = build_infra_graph([{"hostname": "app.example.org", "ips": ["198.51.100.20"], "asn": "AS64512", "evidence_id": "EV-1"}])
    assert len(g["nodes"]) >= 3 and len(g["edges"]) >= 2
    print("CYBER-LAB-02 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
