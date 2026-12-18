import sys
from osint_atlas.corp_record_normalizer import normalize_corp_name
def main() -> int:
    norm = normalize_corp_name("Meridian Freight, Ltd.")
    assert "meridian freight" in norm.lower()
    print("FININT-LAB-01 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
