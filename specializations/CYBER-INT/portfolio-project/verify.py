import sys
from osint_atlas.infra_graph import build_infra_graph
from osint_atlas.specializations.competency import score_portfolio_rubric
from osint_atlas.specializations.workspaces import cyber_prioritize_vulnerability
def main() -> int:
    g = build_infra_graph([{"hostname": "edge.example.org", "ips": ["203.0.113.8"], "asn": "AS64599", "evidence_id": "EV-C1"}])
    s = cyber_prioritize_vulnerability(cvss_base=8.1, epss_prob=0.88, in_cisa_kev=True, asset_criticality="critical")
    assert len(g["edges"]) >= 2 and s["remediation_tier"] == "P1_IMMEDIATE"
    pts, _ = score_portfolio_rubric({"intelligence_planning": 10, "technical_methodology": 15, "tool_selection": 10, "evidence_integrity": 10, "implementation_quality": 15, "analytical_reasoning": 15, "validation_and_uncertainty": 10, "professional_reporting": 10, "reproducibility": 5})
    assert pts == 100
    print("PORTFOLIO CYBER-INT VERIFIED PASS (100/100)")
    return 0
if __name__ == "__main__": sys.exit(main())
