# TECH-INT Professional Investigative Methodology

Follows the unified 19-step lifecycle in [../METHODOLOGY_LIBRARY.md](../METHODOLOGY_LIBRARY.md).

## TECH-INT-Specific Analytical Controls & Escalation Decision Tree
- Enforce **Receive-Only & Synthetic Scope**: verify SigMF provenance (`sample_rate_hz`, gain, center frequency) before computing SNR or bandwidth estimates.
- Reject uncalibrated relative dBFS values masquerading as absolute physical dBm field strength.
