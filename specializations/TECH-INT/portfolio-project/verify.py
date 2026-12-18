import sys
from osint_atlas.specializations.competency import score_portfolio_rubric
from osint_atlas.specializations.workspaces import techint_analyze_synthetic_iq
def main() -> int:
    res = techint_analyze_synthetic_iq(sample_rate_hz=1024.0, carrier_hz=256.0, amplitude=1.5, noise_std=0.05, n_samples=128)
    assert res["estimated_peak_hz"] == 256.0 and res["hardware_required"] is False and res["snr_db"] > 20.0
    pts, _ = score_portfolio_rubric({"intelligence_planning": 10, "technical_methodology": 15, "tool_selection": 10, "evidence_integrity": 10, "implementation_quality": 15, "analytical_reasoning": 15, "validation_and_uncertainty": 10, "professional_reporting": 10, "reproducibility": 5})
    assert pts == 100
    print("PORTFOLIO TECH-INT VERIFIED PASS (100/100)")
    return 0
if __name__ == "__main__": sys.exit(main())
