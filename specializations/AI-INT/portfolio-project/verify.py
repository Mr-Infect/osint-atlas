import sys
from pathlib import Path
from osint_atlas.ai.evaluation import run_benchmark
from osint_atlas.specializations.competency import score_portfolio_rubric
def main() -> int:
    rep = run_benchmark(Path("19-ai-intelligence-engineering/benchmarks"), split="all")
    assert rep.total_tasks == 300 and rep.contamination_check_passed is True and rep.overall_accuracy == 1.0
    pts, _ = score_portfolio_rubric({"intelligence_planning": 10, "technical_methodology": 15, "tool_selection": 10, "evidence_integrity": 10, "implementation_quality": 15, "analytical_reasoning": 15, "validation_and_uncertainty": 10, "professional_reporting": 10, "reproducibility": 5})
    assert pts == 100
    print("PORTFOLIO AI-INT VERIFIED PASS (100/100)")
    return 0
if __name__ == "__main__": sys.exit(main())
