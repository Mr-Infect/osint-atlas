import json, sys
from pathlib import Path
from osint_atlas.specializations.observatory import UndergroundObservatory, classify_exposure_claim
def main() -> int:
    base = Path("specializations/DARKINT/datasets/small")
    obs = UndergroundObservatory(base)
    truth = json.loads((base / "ground_truth.json").read_text())["claim_ground_truth"]
    claims = obs.load_jsonl("exposure_claims.jsonl")
    assert len(claims) == 50
    for c in claims:
        res = classify_exposure_claim(c)
        assert res.classification == truth[c["claim_id"]]
    print("DARKINT-LAB-02 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
