import sys
from osint_atlas.specializations.workspaces import techint_analyze_synthetic_iq
def main() -> int:
    lo = techint_analyze_synthetic_iq(sample_rate_hz=2000.0, carrier_hz=125.0, amplitude=1.0, noise_std=0.05, n_samples=64)
    hi = techint_analyze_synthetic_iq(sample_rate_hz=2000.0, carrier_hz=500.0, amplitude=1.0, noise_std=0.05, n_samples=64)
    assert lo["estimated_peak_hz"] < hi["estimated_peak_hz"] and hi["estimated_peak_hz"] == 500.0
    print("TECHINT-LAB-02 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
