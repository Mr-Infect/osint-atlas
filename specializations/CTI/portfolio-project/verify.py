import sys, tempfile
from pathlib import Path
from osint_atlas.dw_stix_engine import build_indicator_bundle, validate_stix_bundle
from osint_atlas.intel_db import IntelligenceDatabase
from osint_atlas.specializations.competency import score_portfolio_rubric
from osint_atlas.specializations.workspaces import cti_match_sigma_and_score

def main() -> int:
    with tempfile.TemporaryDirectory() as td:
        db = IntelligenceDatabase(Path(td) / "cti_ops.sqlite")
        db.create_case("CASE-CTI-P", "CTI Operations Center Portfolio", "Synthetic")
        b = build_indicator_bundle("c2-alpha.example.org", tlp="GREEN", confidence=80)
        val = validate_stix_bundle(b)
        sig = cti_match_sigma_and_score([{"type": "domain", "value": "c2-alpha.example.org"}], [{"query_name": "c2-alpha.example.org"}])
        assert val["valid"] is True and sig["hit_count"] == 1
        pts, band = score_portfolio_rubric({
            "intelligence_planning": 10, "technical_methodology": 15, "tool_selection": 10,
            "evidence_integrity": 10, "implementation_quality": 15, "analytical_reasoning": 15,
            "validation_and_uncertainty": 10, "professional_reporting": 10, "reproducibility": 5,
        })
        assert pts == 100 and "Exceptional" in band
    print("PORTFOLIO CTI VERIFIED PASS (100/100)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
