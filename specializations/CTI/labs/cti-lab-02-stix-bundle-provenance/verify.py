import sys
from osint_atlas.dw_stix_engine import build_indicator_bundle, validate_stix_bundle
def main() -> int:
    b = build_indicator_bundle("c2.example.org", tlp="GREEN", confidence=75)
    val = validate_stix_bundle(b)
    assert val["valid"] is True and val["object_count"] >= 1
    print("CTI-LAB-02 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
