import sys
from osint_atlas.specializations.workspaces import techint_analyze_synthetic_iq
def main() -> int:
    clean = techint_analyze_synthetic_iq(sample_rate_hz=1000.0, carrier_hz=200.0, amplitude=2.0, noise_std=0.05)
    noisy = techint_analyze_synthetic_iq(sample_rate_hz=1000.0, carrier_hz=200.0, amplitude=2.0, noise_std=1.5)
    assert clean["snr_db"] - noisy["snr_db"] > 25.0
    print("TECHINT-LAB-03 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
