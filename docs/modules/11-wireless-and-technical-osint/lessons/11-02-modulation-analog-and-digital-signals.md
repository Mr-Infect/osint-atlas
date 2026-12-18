# Chapter 11-02: Analog and Digital Signal Modulation

- **Alignment**: `GOSI-OBJ-05` (Supplementary Deep Technical Practitioner Track)
- **Execution Mode**: `Local processing` (pure-Python stdlib + optional SigMF/SDR tools; zero live transmission)

![Diagram](../assets/modulation-ask-fsk-psk.svg)

## 1. Architecture, Physics & Core Concepts

Carriers convey information by modulating Amplitude (AM/ASK/OOK), Frequency (FM/FSK), Phase (PSK), or both amplitude and phase simultaneously (QAM constellations). While simple On-Off Keying (OOK) telemetry weather stations toggle carrier presence cleanly in time-domain envelopes, modern Wi-Fi uses Orthogonal Frequency Division Multiplexing (OFDM) packed with 64-QAM or 256-QAM subcarriers.

Analysts identify modulation families visually from waterfalls and constellation diagrams without decoding proprietary payloads: continuous vertical energy ridges with uniform envelope indicate FSK shifts, while periodic narrow pulses indicate ASK/OOK.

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
