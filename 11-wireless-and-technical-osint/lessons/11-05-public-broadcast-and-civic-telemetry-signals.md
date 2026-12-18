# Chapter 11-05: Public Broadcasts and Civic Telemetry Signals

- **Alignment**: `GOSI-OBJ-03` (Supplementary Deep Technical Practitioner Track)
- **Execution Mode**: `Local processing` (pure-Python stdlib + optional SigMF/SDR tools; zero live transmission)

![Diagram](../assets/em-waveform-and-spectrum.svg)

## 1. Architecture, Physics & Core Concepts

Numerous high-value open-source civic signals broadcast unencrypted safety and coordination telemetry expressly designed for public reception: NOAA Weather Radio SAME alerts (`162.400–162.550 MHz`), aviation ADS-B transponders (`1090 MHz`), maritime AIS (`161.975 / 162.025 MHz`), and unlicensed short-range ISM sensor telemetry (`433.92 / 868 / 915 MHz`).

Always corroborate RF telemetry (e.g., ADS-B ICAO hex codes) with open aviation registries, keeping in mind position spoofing, unauthenticated plain broadcast injection risks, and regional receive-only legal restrictions.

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
