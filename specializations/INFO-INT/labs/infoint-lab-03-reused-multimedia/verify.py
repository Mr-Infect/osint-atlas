import sys
from osint_atlas.perceptual_hash import hamming_distance
def main() -> int:
    d_near = hamming_distance("ffffffff00000000", "fffffff000000000")
    d_far = hamming_distance("ffffffff00000000", "00000000ffffffff")
    assert d_near < d_far
    print("INFOINT-LAB-03 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
