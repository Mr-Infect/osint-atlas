# TECH-INT Tool Selection Framework

See centralized catalog at [../TOOL_CATALOG.md](../TOOL_CATALOG.md).

| Ecosystem Tool | Purpose | License / Tier | Offline Alternative Inside `.venv` |
|---|---|---|---|
| `workspaces.techint_analyze_synthetic_iq` | Zero-Dep Complex IQ Generator, DFT & SNR | MIT / Local | 100% pure-Python stdlib complex FFT math |
| `iq_sigmf_analyzer.py` & `fft_spectrum_analyzer.py` | SigMF Header Validation & Peak Detection | MIT / Local | `osint-iq`, `osint-fft` |
| GNU Radio / Inspectrum / URH | DSP Flowgraphs & Offline IQ Visualization | GPL-3.0 / Free | Offline synthetic SigMF fixtures |
| RTL-SDR / HackRF One (Optional Hardware) | Receive-Only Lab Concepts & ADC Limits | Optional | NOT required for any mandatory exercise |
