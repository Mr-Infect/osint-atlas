# Chapter 11-01: Radio Frequency and Electromagnetic Fundamentals

- **Alignment**: `GOSI-OBJ-05` (Supplementary Deep Technical Practitioner Track)
- **Execution Mode**: `Local processing` (pure-Python stdlib + optional SigMF/SDR tools; zero live transmission)

![Diagram](../assets/em-waveform-and-spectrum.svg)

## 1. Architecture, Physics & Core Concepts

Waves travel at $c \approx 2.9979 \times 10^8\text{ m/s}$, relating wavelength $\lambda$ and frequency $f$ via $\lambda = c / f$. RF engineers express absolute power on logarithmic decibel-milliwatt scales ($P_{\text{dBm}} = 10\log_{10}(P_{\text{mW}})$) because received signals span twelve orders of magnitude between a $1\text{ W}$ ($+30\text{ dBm}$) transmitter and a $-100\text{ dBm}$ ($0.1\text{ pW}$) distant receiver.

Worked Free-Space Path Loss (FSPL) example at $f = 2.45\text{ GHz}$ and distance $d = 100\text{ m}$ ($0.1\text{ km}$): $\text{FSPL(dB)} = 20\log_{10}(d_{\text{m}}) + 20\log_{10}(f_{\text{Hz}}) - 147.55 = 40 + 187.78 - 147.55 \approx 80.2\text{ dB}$ attenuation in ideal line-of-sight before obstacles, walls, or antenna polarization mismatch even begin!

Receive-only OSINT laws prohibit unauthorized transmissions and unauthorized decryption of private non-public traffic.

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
