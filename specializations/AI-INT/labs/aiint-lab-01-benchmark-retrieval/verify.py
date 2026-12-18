import sys
from pathlib import Path
from osint_atlas.ai.evaluation import run_benchmark
def main() -> int:
    rep = run_benchmark(Path("19-ai-intelligence-engineering/benchmarks"), split="test")
    assert rep.total_tasks == 150 and rep.contamination_check_passed is True and rep.overall_accuracy == 1.0
    print("AIINT-LAB-01 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
