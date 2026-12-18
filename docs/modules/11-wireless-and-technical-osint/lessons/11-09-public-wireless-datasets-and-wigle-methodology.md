# Chapter 11-09: Public Wireless Datasets and Wardriving Verification

- **Alignment**: `GOSI-OBJ-03` (Supplementary Deep Technical Practitioner Track)
- **Execution Mode**: `Local processing` (pure-Python stdlib + optional SigMF/SDR tools; zero live transmission)

![Diagram](../assets/wifi-80211-management-frames.svg)

## 1. Architecture, Physics & Core Concepts

Crowdsourced BSSID geolocation platforms (such as WiGLE, plus historical OS vendor Wi-Fi positioning caches) archive user-submitted GPS coordinates paired with observed SSIDs and BSSIDs. In legitimate investigative OSINT, analysts cross-check public organizational Wi-Fi infrastructure footprints only carefully.

Critical failure modes make standalone public wardriving records unreliable: mobile bus/train hotspot routers move continuously across cities (creating false spatial clusters across transit routes), routers relocate across corporate offices, and stale 2016 entries misrepresent current reality.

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
