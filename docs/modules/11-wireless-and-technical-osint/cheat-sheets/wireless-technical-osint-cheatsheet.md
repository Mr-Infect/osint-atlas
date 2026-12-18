# Wireless & Technical OSINT Cheat Sheet

## Key Formulas
- Wavelength: `lambda = c / f` (`c ~= 2.9979e8 m/s`). At 2.45 GHz, `lambda ~= 12.2 cm`.
- Decibel Milliwatts: `dBm = 10 * log10(P_mW)` (`1 mW = 0 dBm`, `100 mW = +20 dBm`, `-90 dBm = 1 picowatt`).
- Complex Nyquist Criterion: Complex IQ `Fs >= Signal Bandwidth` (whereas real-only ADC requires `Fs >= 2 * F_max`).
- FFT Bin Spacing (RBW): `delta_f = Fs / N_fft`.

## MAC Address Bit Check (`Byte 0`)
- Check `byte0 & 0x02`:
  - `0` -> Globally Administered IEEE OUI (factory vendor hardware candidate).
  - `1` -> Locally Administered / Randomized MAC (second hex nibble in `{2, 3, 6, 7, a, b, e, f}` — NEVER look up vendor OUI or count raw distinct MACs as distinct people!).

## OSINT-ATLAS Pure-Python CLIs (`Local processing`)
```bash
.venv/bin/osint-rf-gen --out-dir 11-wireless-and-technical-osint/datasets
.venv/bin/osint-iq 11-wireless-and-technical-osint/datasets/synth_ism_433mhz.sigmf-meta
.venv/bin/osint-fft 11-wireless-and-technical-osint/datasets/synth_ism_433mhz.sigmf-meta --svg spectrum.svg
.venv/bin/osint-wifi 11-wireless-and-technical-osint/datasets/synth_80211_capture.pcap
```
