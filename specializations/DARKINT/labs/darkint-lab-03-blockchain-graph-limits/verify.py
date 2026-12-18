import sys
from pathlib import Path
from osint_atlas.specializations.observatory import UndergroundObservatory
def main() -> int:
    obs = UndergroundObservatory(Path("specializations/DARKINT/datasets/small"))
    res = obs.trace_transaction_hops("bc1qsyn0001example", max_hops=2)
    assert res["traversed_edges"] > 0 and "NOT wallet ownership identity" in res["attribution_note"]
    print("DARKINT-LAB-03 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
