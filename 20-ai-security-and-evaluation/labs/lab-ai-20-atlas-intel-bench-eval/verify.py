"""Verify LAB-AI-20."""
import sys
from pathlib import Path
from osint_atlas.ai.evaluation import run_benchmark

def main() -> int:
    rep = run_benchmark(Path("19-ai-intelligence-engineering/benchmarks"), split="all")
    assert rep.total_tasks == 300
    assert rep.contamination_check_passed is True
    assert rep.overall_accuracy == 1.0
    print("LAB-AI-20 VERIFIED PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
