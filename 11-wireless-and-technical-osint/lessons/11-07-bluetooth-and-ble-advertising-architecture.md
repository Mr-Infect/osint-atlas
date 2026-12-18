# Chapter 11-07: Bluetooth and BLE Advertising Architecture

- **Alignment**: `GOSI-OBJ-05` (Supplementary Deep Technical Practitioner Track)
- **Execution Mode**: `Local processing` (pure-Python stdlib + optional SigMF/SDR tools; zero live transmission)

![Diagram](../assets/ble-advertising-channels.svg)

## 1. Architecture, Physics & Core Concepts

Bluetooth Low Energy separates connection-oriented data from three dedicated advertising channels (`37 = 2402 MHz`, `38 = 2426 MHz`, `39 = 2480 MHz`) deliberately positioned between crowded Wi-Fi channels `1, 6, 11` to resist interference. BLE GAP (Generic Access Profile) advertising packets expose flags, TX power calibration hints, short device names, and manufacturer company IDs.

OSINT audits on owned facilities evaluate unintended hardware leakage (medical equipment, building HVAC gateways broadcasting vendor identifiers) while recognizing modern Resolvable Private Addresses (RPAs) rotate identifiers routinely.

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
