import sys
from osint_atlas.specializations.workspaces import techint_analyze_synthetic_iq
def main() -> int:
    res = techint_analyze_synthetic_iq(sample_rate_hz=1000.0, carrier_hz=250.0, amplitude=2.0, noise_std=0.1, n_samples=128)
    assert res["estimated_peak_hz"] == 250.0 and res["snr_db"] > 20.0 and res["hardware_required"] is False
    print("TECHINT-LAB-01 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
