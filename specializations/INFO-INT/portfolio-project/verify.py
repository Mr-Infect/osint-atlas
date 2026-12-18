import sys
from osint_atlas.perceptual_hash import hamming_distance
from osint_atlas.source_eval import evaluate_sources
from osint_atlas.specializations.competency import score_portfolio_rubric
def main() -> int:
    src = evaluate_sources([{"source_id": "A", "reliability": "C", "credibility": "3", "root_origin_id": "R1"}, {"source_id": "B", "reliability": "C", "credibility": "3", "root_origin_id": "R1"}])
    assert src["independent_root_count"] == 1 and hamming_distance("ff00", "fe00") == 1
    pts, _ = score_portfolio_rubric({"intelligence_planning": 10, "technical_methodology": 15, "tool_selection": 10, "evidence_integrity": 10, "implementation_quality": 15, "analytical_reasoning": 15, "validation_and_uncertainty": 10, "professional_reporting": 10, "reproducibility": 5})
    assert pts == 100
    print("PORTFOLIO INFO-INT VERIFIED PASS (100/100)")
    return 0
if __name__ == "__main__": sys.exit(main())
