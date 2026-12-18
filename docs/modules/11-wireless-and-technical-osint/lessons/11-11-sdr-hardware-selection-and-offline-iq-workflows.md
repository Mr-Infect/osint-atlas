# Chapter 11-11: SDR Hardware Selection and Offline SigMF Workflows

- **Alignment**: `GOSI-OBJ-05` (Supplementary Deep Technical Practitioner Track)
- **Execution Mode**: `Local processing` (pure-Python stdlib + optional SigMF/SDR tools; zero live transmission)

![Diagram](../assets/sdr-iq-quadrature-architecture.svg)

## 1. Architecture, Physics & Core Concepts

Students on modest laptops (`4–8 GB RAM`) perform complete professional RF signal intelligence using SigMF `.sigmf-data` / `.sigmf-meta` offline captures (`osint-iq`, `osint-fft`) with `$0` hardware cost. For optional passive RX learning: RTL-SDR v3/v4 (`~$30`, `500 kHz–1.75 GHz`, 8-bit RX-only, zero TX hazard) outperforms HackRF (`~$300`, `1 MHz–6 GHz`, 8-bit half-duplex transceiver) for beginners due to zero risk of accidental illegal RF emission.

Always check Linux `udev` rules, macOS/Windows USB driver signing (Zadig), and WSL2 `usbipd-win` latency dropouts before troubleshooting physical dongles.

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
