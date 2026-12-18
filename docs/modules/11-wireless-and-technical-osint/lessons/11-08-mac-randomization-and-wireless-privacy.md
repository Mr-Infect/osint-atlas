# Chapter 11-08: MAC Address Randomization and Privacy Defenses

- **Alignment**: `GOSI-OBJ-02` (Supplementary Deep Technical Practitioner Track)
- **Execution Mode**: `Local processing` (pure-Python stdlib + optional SigMF/SDR tools; zero live transmission)

![Diagram](../assets/mac-randomization-bitfield.svg)

## 1. Architecture, Physics & Core Concepts

Modern Android, iOS, macOS, Windows, and Linux endpoints mitigate passive tracking by setting bit `1` (`0x02`, the IEEE Universally/Locally Administered U/L bit) of octet zero to `1` and generating rotating pseudo-random 46-bit hardware identifiers during probe scanning and per-SSID association.

Consequently, the second hex digit of every locally randomized MAC falls exclusively within `{2, 3, 6, 7, a, b, e, f}`. Counting `500` unique randomized probe MACs in a lobby capture does NOT imply `500` distinct visitors—often just `40` phones scanning repeatedly! Verify randomized vs factory OUIs cleanly with `osint-wifi`.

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
