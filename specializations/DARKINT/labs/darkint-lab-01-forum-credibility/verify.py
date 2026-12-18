import sys
from pathlib import Path
from osint_atlas.specializations.observatory import UndergroundObservatory
def main() -> int:
    obs = UndergroundObservatory(Path("specializations/DARKINT/datasets/small"))
    dups = obs.detect_duplicate_ads()
    assert dups["total_ads"] == 100 and dups["duplicate_clusters"] > 0
    print("DARKINT-LAB-01 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
