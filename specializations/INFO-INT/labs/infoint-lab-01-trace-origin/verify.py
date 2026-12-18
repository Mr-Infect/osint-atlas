import sys
from osint_atlas.source_eval import evaluate_sources
def main() -> int:
    res = evaluate_sources([
        {"source_id": "S1", "reliability": "D", "credibility": "4", "root_origin_id": "ORIG-0"},
        {"source_id": "S2", "reliability": "D", "credibility": "4", "root_origin_id": "ORIG-0"},
        {"source_id": "S3", "reliability": "B", "credibility": "2", "root_origin_id": "ORIG-IND"},
    ])
    assert res["independent_root_count"] == 2
    print("INFOINT-LAB-01 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
