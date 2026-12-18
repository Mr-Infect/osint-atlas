# Chapter 11-04: Spectrum Analysis, FFT Mathematics, and Waterfalls

- **Alignment**: `GOSI-OBJ-05` (Supplementary Deep Technical Practitioner Track)
- **Execution Mode**: `Local processing` (pure-Python stdlib + optional SigMF/SDR tools; zero live transmission)

![Diagram](../assets/fft-windowing-and-waterfall.svg)

## 1. Architecture, Physics & Core Concepts

The Discrete Fourier Transform converts $N$ time-domain I/Q samples into $N$ discrete frequency bins spaced by Resolution Bandwidth $\Delta f = F_s / N$. Multiplying raw time slices by tapered Hann or Blackman-Harris windows suppresses spectral leakage sidelobes caused by discontinuous periodic truncation boundaries.

Stacked sequential FFT power rows render a time-frequency Waterfall spectrogram—revealing pulsed bursts (`-240 kHz` in `synth_ism_433mhz.sigmf-data`) alongside continuous beacons (`+125 kHz`). Beware central `0 Hz` DC spikes caused by Zero-IF ADC imbalance rather than real transmitters! Test offline via `.venv/bin/osint-fft --svg spectrum.svg` (`Local processing`).

## 2. Investigative Workflow & Command Reference

1. Acquire passive/consented offline archives (`SigMF` `.sigmf-meta` + `.sigmf-data`, or synthetic `libpcap` `.pcap`) and record SHA-256 / SHA-512 hashes.
2. Inspect metadata and spectral/frame traits using OSINT-ATLAS CLIs (`Local processing`):

```bash
.venv/bin/osint-iq 11-wireless-and-technical-osint/datasets/synth_ism_433mhz.sigmf-meta
.venv/bin/osint-fft 11-wireless-and-technical-osint/datasets/synth_ism_433mhz.sigmf-meta --svg spectrum.svg
.venv/bin/osint-wifi 11-wireless-and-technical-osint/datasets/synth_80211_capture.pcap
```

3. Cross-validate anomalies (`Evil Twin` BSSID mismatch, phantom `0 Hz` DC offsets, mobile WiGLE records, randomized `U/L=1` MAC inflation) before drawing conclusions.

## 3. Limitations, Common Mistakes & Ethical Boundaries

- **Common Mistake**: Treating randomized probe MAC counts as unique people or converting RSSI readings straight into exact meters without path-loss/multipath calibration.
- **Legal & Ethical Rule**: Strictly passive reception of public broadcasts or owned/consented lab fixtures. Never jam, inject deauthentication frames onto third-party networks, transmit on licensed frequencies, or correlate wireless identifiers to private individuals.

## 4. Authoritative References

- [Module 11 Authoritative Sources](../references/SOURCES.md)
