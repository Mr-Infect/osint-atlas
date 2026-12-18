# Chapter 11-03: Software-Defined Radio Architecture and Complex I/Q

- **Alignment**: `GOSI-OBJ-05` (Supplementary Deep Technical Practitioner Track)
- **Execution Mode**: `Local processing` (pure-Python stdlib + optional SigMF/SDR tools; zero live transmission)

![Diagram](../assets/sdr-iq-quadrature-architecture.svg)

## 1. Architecture, Physics & Core Concepts

An SDR moves tuning, filtering, demodulation, and decoding from fixed analog hardware components into flexible host DSP software. Hardware front-ends multiply incoming RF by orthogonal cosine (`I`, In-Phase) and sine (`Q`, Quadrature) local oscillators, producing complex baseband samples $x[n] = I[n] + jQ[n]$.

Complex I/Q sampling halves required ADC sample rate per Hz of usable span ($F_s \ge BW$ rather than $2\times BW$) AND cleanly resolves positive frequency offsets ($+f$) above $F_c$ separately from negative offsets ($-f$) below $F_c$. Dynamic range scales linearly with ADC resolution ($\text{SQNR} \approx 6.02N + 1.76\text{ dB}$, yielding `~50 dB` for 8-bit RTL-SDR and `~74 dB` for 12-bit receivers). Verify integrity with `.venv/bin/osint-iq` (`Local processing`).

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
