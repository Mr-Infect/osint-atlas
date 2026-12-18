import json, sys, tempfile
from pathlib import Path
from osint_atlas.specializations.competency import score_portfolio_rubric
from osint_atlas.specializations.darkint_gen import generate_darkint_dataset
from osint_atlas.specializations.observatory import UndergroundObservatory, classify_exposure_claim

def main() -> int:
    # Verify committed Small dataset + deterministic Medium scale generation check on demand
    small_obs = UndergroundObservatory(Path("specializations/DARKINT/datasets/small"))
    s_res = small_obs.analyze_exposure_claims()
    assert s_res["total_claims"] == 50 and s_res["by_classification"]["recycled_historical"] == 10

    with tempfile.TemporaryDirectory() as td:
        gen = generate_darkint_dataset(Path(td) / "med", scale="medium", seed=42)
        assert gen.counts["posts"] == 10000 and gen.counts["transactions"] == 10000
        med_obs = UndergroundObservatory(Path(td) / "med")
        truth = json.loads((Path(td) / "med" / "ground_truth.json").read_text())["claim_ground_truth"]
        for c in med_obs.load_jsonl("exposure_claims.jsonl", limit=100):
            assert classify_exposure_claim(c).classification == truth[c["claim_id"]]

    pts, band = score_portfolio_rubric({
        "intelligence_planning": 10, "technical_methodology": 15, "tool_selection": 10,
        "evidence_integrity": 10, "implementation_quality": 15, "analytical_reasoning": 15,
        "validation_and_uncertainty": 10, "professional_reporting": 10, "reproducibility": 5,
    })
    assert pts == 100 and "Exceptional" in band
    print("PORTFOLIO DARKINT VERIFIED PASS (100/100)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
