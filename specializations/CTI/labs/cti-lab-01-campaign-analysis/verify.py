import sys
from osint_atlas.ach_engine import evaluate_ach_matrix
def main() -> int:
    res = evaluate_ach_matrix({
        "question": "Shared VPS attribution",
        "hypotheses": [{"id": "H1", "title": "Single actor"}, {"id": "H2", "title": "Multi-tenant VPS turnover"}],
        "evidence": [{"id": "E1", "reliability": "high", "ratings": {"H1": "I", "H2": "C"}}],
    })
    assert res["rankings"][0]["hypothesis_id"] == "H2"
    print("CTI-LAB-01 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
