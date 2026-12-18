# Chapter 11-06: IEEE 802.11 Wi-Fi Architecture and Management Frames

- **Alignment**: `GOSI-OBJ-05` (Supplementary Deep Technical Practitioner Track)
- **Execution Mode**: `Local processing` (pure-Python stdlib + optional SigMF/SDR tools; zero live transmission)

![Diagram](../assets/wifi-80211-management-frames.svg)

## 1. Architecture, Physics & Core Concepts

IEEE 802.11 divides frames into Management (`Type 0`: Beacons, Probe Requests, Authentication), Control (`Type 1`: RTS/CTS/ACK), and Data (`Type 2`). Even when enterprise networks run WPA2/WPA3-AES encryption protecting Data frames, unencrypted Management headers broadcast BSSID (`48-bit MAC`), SSID (`Tag 0`), supported rates, and RSN security suite capabilities.

Authorized defenders inspect management headers (`osint-wifi`) cleanly offline to spot legacy weak WEP/TKIP ciphers or unauthorized `multi-BSSID` clones advertising an identical corporate SSID (`Evil Twin` exposure).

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
