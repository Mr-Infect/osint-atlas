# Glossary — Module 11

- **Baseband I/Q**: In-phase (`I`) and Quadrature (`Q`, 90 degrees phase-shifted) orthogonal signals forming complex baseband samples `I + jQ`, enabling asymmetric positive and negative spectrum distinction around center frequency `Fc`.
- **BSSID**: Basic Service Set Identifier — the 48-bit MAC identifier of a wireless access point radio interface.
- **dBm**: Decibels relative to 1 milliwatt (`P_dBm = 10 * log10(P_mW)`).
- **dBFS**: Decibels relative to digital Full Scale (`0 dBFS` is maximum representable ADC amplitude).
- **FSPL**: Free-Space Path Loss, growing as `20*log10(d) + 20*log10(f) + constant`.
- **Locally Administered MAC (`U/L = 1`)**: IEEE 802 address where bit 1 (`0x02`) of the first octet is set, routinely used by OS privacy MAC randomization.
- **OUI**: Organizationally Unique Identifier (first 24 bits of a globally unique hardware MAC address assigned by IEEE RA).
- **RBW**: Resolution Bandwidth (`Fs / N_fft`), governing minimum frequency separation distinguishable in an FFT plot.
- **SigMF**: Signal Metadata Format separating binary samples (`.sigmf-data`) from standardized JSON provenance/annotations (`.sigmf-meta`).
- **SSID**: Service Set Identifier (human-readable up to 32-byte Wi-Fi network name inside management frames).
