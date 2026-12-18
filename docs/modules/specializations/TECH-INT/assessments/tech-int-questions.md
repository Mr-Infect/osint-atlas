# TECH-INT Specialization Assessment (Wireless and Technical Intelligence)

Total verified original practice questions: **30**.
Run interactively via CLI: `.venv/bin/osint-exam --module SPEC-TECH-INT --count 10`.

## 1. `SPEC-TECH-INT-Q001` (SPEC-TECH-INT | beginner)

[TECH-INT Foundation #1] What happens physically when an SDR digitizes a signal exceeding half its sample rate ($f_s / 2$) without anti-aliasing filtering?

- **A**: Nyquist violation causes high-frequency energy to fold/alias falsely into baseband spectrum bins.
- **B**: Signal-to-Noise Ratio doubles automatically.
- **C**: IQ quadrature phase shifts cleanly by 360 degrees.
- **D**: GGUF weights overflow FP16 bounds.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Nyquist violation causes high-frequency energy to fold/alias falsely into baseband spectrum bins. [TECHINT-01].

    - **Why B is incorrect**: Incorrect: 'Signal-to-Noise Ratio doubles automatically.' conflicts with TECH-INT standards (TECHINT-01).
    - **Why C is incorrect**: Incorrect: 'IQ quadrature phase shifts cleanly by 360 degrees.' conflicts with TECH-INT standards (TECHINT-01).
    - **Why D is incorrect**: Incorrect: 'GGUF weights overflow FP16 bounds.' conflicts with TECH-INT standards (TECHINT-01).

## 2. `SPEC-TECH-INT-Q002` (SPEC-TECH-INT | beginner)

[TECH-INT Foundation #2] Why does OSINT-ATLAS emphasize strictly receive-only architectures and synthetic SigMF IQ files for mandatory RF training?

- **A**: RTL-SDR dongles cannot read frequencies above 1 MHz.
- **B**: Avoids unlawful unauthorized radio transmission/interference, avoids private communication interception, and runs hardware-free on any CPU.
- **C**: FFTs forbid complex floating-point arrays.
- **D**: Software receivers generate unlicensed RF carrier waves.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Avoids unlawful unauthorized radio transmission/interference, avoids private communication interception, and runs hardware-free on any CPU. [TECHINT-02].

    - **Why A is incorrect**: Incorrect: 'RTL-SDR dongles cannot read frequencies above 1 MHz.' conflicts with TECH-INT standards (TECHINT-02).
    - **Why C is incorrect**: Incorrect: 'FFTs forbid complex floating-point arrays.' conflicts with TECH-INT standards (TECHINT-02).
    - **Why D is incorrect**: Incorrect: 'Software receivers generate unlicensed RF carrier waves.' conflicts with TECH-INT standards (TECHINT-02).

## 3. `SPEC-TECH-INT-Q003` (SPEC-TECH-INT | beginner)

[TECH-INT Foundation #3] In baseband IQ processing, what advantage do complex `(I + jQ)` quadrature samples provide over real-only ADC sampling?

- **A**: Eliminates quantization noise bits entirely.
- **B**: Replaces antenna polarization physically.
- **C**: Distinguishes positive vs negative frequency offsets around the tuned center frequency cleanly and preserves instantaneous phase/amplitude.
- **D**: Decrypts WPA3 enterprise handshakes cleanly.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Distinguishes positive vs negative frequency offsets around the tuned center frequency cleanly and preserves instantaneous phase/amplitude. [TECHINT-03].

    - **Why A is incorrect**: Incorrect: 'Eliminates quantization noise bits entirely.' conflicts with TECH-INT standards (TECHINT-03).
    - **Why B is incorrect**: Incorrect: 'Replaces antenna polarization physically.' conflicts with TECH-INT standards (TECHINT-03).
    - **Why D is incorrect**: Incorrect: 'Decrypts WPA3 enterprise handshakes cleanly.' conflicts with TECH-INT standards (TECHINT-03).

## 4. `SPEC-TECH-INT-Q004` (SPEC-TECH-INT | beginner)

[TECH-INT Foundation #4] Why apply window functions (e.g., Hann or Blackman-Harris) prior to computing an FFT periodogram?

- **A**: Doubles ADC bit resolution from 8 to 16 bits.
- **B**: Eliminates thermal receiver noise floor physically.
- **C**: Converts FSK tones into legal JSON schemas.
- **D**: Tapers block discontinuities cleanly to reduce spectral leakage sidelobes across adjacent bins.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Tapers block discontinuities cleanly to reduce spectral leakage sidelobes across adjacent bins. [TECHINT-03].

    - **Why A is incorrect**: Incorrect: 'Doubles ADC bit resolution from 8 to 16 bits.' conflicts with TECH-INT standards (TECHINT-03).
    - **Why B is incorrect**: Incorrect: 'Eliminates thermal receiver noise floor physically.' conflicts with TECH-INT standards (TECHINT-03).
    - **Why C is incorrect**: Incorrect: 'Converts FSK tones into legal JSON schemas.' conflicts with TECH-INT standards (TECHINT-03).

## 5. `SPEC-TECH-INT-Q005` (SPEC-TECH-INT | beginner)

[TECH-INT Foundation #5] What distinguishes Amplitude Shift Keying (ASK), Frequency Shift Keying (FSK), and Phase Shift Keying (PSK)?

- **A**: Digital symbols modulate carrier envelope magnitude (ASK), instantaneous frequency deviations (FSK), or carrier phase steps (PSK).
- **B**: Different STIX 2.1 indicator versioning headers.
- **C**: Optical NDVI vs NDWI spectral band formulas.
- **D**: Signed vs unsigned SQLite integer row IDs.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Digital symbols modulate carrier envelope magnitude (ASK), instantaneous frequency deviations (FSK), or carrier phase steps (PSK). [TECHINT-04].

    - **Why B is incorrect**: Incorrect: 'Different STIX 2.1 indicator versioning headers.' conflicts with TECH-INT standards (TECHINT-04).
    - **Why C is incorrect**: Incorrect: 'Optical NDVI vs NDWI spectral band formulas.' conflicts with TECH-INT standards (TECHINT-04).
    - **Why D is incorrect**: Incorrect: 'Signed vs unsigned SQLite integer row IDs.' conflicts with TECH-INT standards (TECHINT-04).

## 6. `SPEC-TECH-INT-Q006` (SPEC-TECH-INT | beginner)

[TECH-INT Foundation #6] Why can low Signal-to-Noise Ratio (SNR) cause automated modulation classifiers to misidentify QAM as noise or lower-order PSK?

- **A**: SNR never affects higher-order constellation symbols.
- **B**: Additive noise smears dense constellation symbols together, collapsing higher-order phase/amplitude separation margins.
- **C**: FFT frequency resolution removes amplitude distortion cleanly.
- **D**: SDR gain controls force constant 60 dB SNR.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Additive noise smears dense constellation symbols together, collapsing higher-order phase/amplitude separation margins. [TECHINT-04].

    - **Why A is incorrect**: Incorrect: 'SNR never affects higher-order constellation symbols.' conflicts with TECH-INT standards (TECHINT-04).
    - **Why C is incorrect**: Incorrect: 'FFT frequency resolution removes amplitude distortion cleanly.' conflicts with TECH-INT standards (TECHINT-04).
    - **Why D is incorrect**: Incorrect: 'SDR gain controls force constant 60 dB SNR.' conflicts with TECH-INT standards (TECHINT-04).

## 7. `SPEC-TECH-INT-Q007` (SPEC-TECH-INT | intermediate)

[TECH-INT Technical #7] Analyzing telemetry for `TECHINT-05`: what legal and ethical prohibition binds wireless and SDR auditing workflows in OSINT-ATLAS?

- **A**: Prohibiting synthetic complex cosine wave generation in Python.
- **B**: Banning FFT spectrum visualization inside Workbench.
- **C**: No intercepting private cellular/encrypted traffic, no jamming/spoofing/unauthorized transmissions, and no sensitive military band monitoring.
- **D**: Requiring costly proprietary spectrum analyzers for all labs.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): No intercepting private cellular/encrypted traffic, no jamming/spoofing/unauthorized transmissions, and no sensitive military band monitoring. [TECHINT-05].

    - **Why A is incorrect**: Incorrect: 'Prohibiting synthetic complex cosine wave generation in Python.' conflicts with TECH-INT standards (TECHINT-05).
    - **Why B is incorrect**: Incorrect: 'Banning FFT spectrum visualization inside Workbench.' conflicts with TECH-INT standards (TECHINT-05).
    - **Why D is incorrect**: Incorrect: 'Requiring costly proprietary spectrum analyzers for all labs.' conflicts with TECH-INT standards (TECHINT-05).

## 8. `SPEC-TECH-INT-Q008` (SPEC-TECH-INT | intermediate)

[TECH-INT Technical #8] Analyzing telemetry for `TECHINT-06`: why record hardware gain, center frequency, sample rate, antenna orientation, and uncertainty in SigMF metadata?

- **A**: SigMF headers encrypt GPS coordinates cleanly.
- **B**: ADC sample rates control SHA-256 checksum length.
- **C**: Antenna impedance converts AM into OFDM.
- **D**: Uncalibrated SDR gains report arbitrary unreferenced dBFS magnitudes rather than absolute calibrated dBm field strength.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Uncalibrated SDR gains report arbitrary unreferenced dBFS magnitudes rather than absolute calibrated dBm field strength. [TECHINT-06].

    - **Why A is incorrect**: Incorrect: 'SigMF headers encrypt GPS coordinates cleanly.' conflicts with TECH-INT standards (TECHINT-06).
    - **Why B is incorrect**: Incorrect: 'ADC sample rates control SHA-256 checksum length.' conflicts with TECH-INT standards (TECHINT-06).
    - **Why C is incorrect**: Incorrect: 'Antenna impedance converts AM into OFDM.' conflicts with TECH-INT standards (TECHINT-06).

## 9. `SPEC-TECH-INT-Q009` (SPEC-TECH-INT | intermediate)

[TECH-INT Technical #9] Analyzing telemetry for `TECHINT-01`: when signal power rises by `+10 dB`, by what linear multiplicative factor did power increase?

- **A**: 10x (`10 * log10(10) = 10 dB`).
- **B**: 2x (`3 dB`).
- **C**: 100x (`20 dB`).
- **D**: Sqrt(10)x.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): 10x (`10 * log10(10) = 10 dB`). [TECHINT-01].

    - **Why B is incorrect**: Incorrect: '2x (`3 dB`).' conflicts with TECH-INT standards (TECHINT-01).
    - **Why C is incorrect**: Incorrect: '100x (`20 dB`).' conflicts with TECH-INT standards (TECHINT-01).
    - **Why D is incorrect**: Incorrect: 'Sqrt(10)x.' conflicts with TECH-INT standards (TECHINT-01).

## 10. `SPEC-TECH-INT-Q010` (SPEC-TECH-INT | intermediate)

[TECH-INT Technical #10] Analyzing telemetry for `TECHINT-03`: in `techint_analyze_synthetic_iq`, if `sample_rate_hz=1000.0` and `carrier_hz=250.0`, where does the clean DFT peak occur?

- **A**: 0.0 Hz DC offset exclusively.
- **B**: Bin corresponding to `250.0 Hz` cleanly below the `500.0 Hz` Nyquist ceiling.
- **C**: Aliased onto `-750 Hz` outside spectrum.
- **D**: Zero magnitude across all bins.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Bin corresponding to `250.0 Hz` cleanly below the `500.0 Hz` Nyquist ceiling. [TECHINT-03].

    - **Why A is incorrect**: Incorrect: '0.0 Hz DC offset exclusively.' conflicts with TECH-INT standards (TECHINT-03).
    - **Why C is incorrect**: Incorrect: 'Aliased onto `-750 Hz` outside spectrum.' conflicts with TECH-INT standards (TECHINT-03).
    - **Why D is incorrect**: Incorrect: 'Zero magnitude across all bins.' conflicts with TECH-INT standards (TECHINT-03).

## 11. `SPEC-TECH-INT-Q011` (SPEC-TECH-INT | intermediate)

[TECH-INT Technical #11] Analyzing telemetry for `TECHINT-01`: what happens physically when an SDR digitizes a signal exceeding half its sample rate ($f_s / 2$) without anti-aliasing filtering?

- **A**: Signal-to-Noise Ratio doubles automatically.
- **B**: IQ quadrature phase shifts cleanly by 360 degrees.
- **C**: Nyquist violation causes high-frequency energy to fold/alias falsely into baseband spectrum bins.
- **D**: GGUF weights overflow FP16 bounds.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Nyquist violation causes high-frequency energy to fold/alias falsely into baseband spectrum bins. [TECHINT-01].

    - **Why A is incorrect**: Incorrect: 'Signal-to-Noise Ratio doubles automatically.' conflicts with TECH-INT standards (TECHINT-01).
    - **Why B is incorrect**: Incorrect: 'IQ quadrature phase shifts cleanly by 360 degrees.' conflicts with TECH-INT standards (TECHINT-01).
    - **Why D is incorrect**: Incorrect: 'GGUF weights overflow FP16 bounds.' conflicts with TECH-INT standards (TECHINT-01).

## 12. `SPEC-TECH-INT-Q012` (SPEC-TECH-INT | intermediate)

[TECH-INT Technical #12] Analyzing telemetry for `TECHINT-02`: why does OSINT-ATLAS emphasize strictly receive-only architectures and synthetic SigMF IQ files for mandatory RF training?

- **A**: RTL-SDR dongles cannot read frequencies above 1 MHz.
- **B**: FFTs forbid complex floating-point arrays.
- **C**: Software receivers generate unlicensed RF carrier waves.
- **D**: Avoids unlawful unauthorized radio transmission/interference, avoids private communication interception, and runs hardware-free on any CPU.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Avoids unlawful unauthorized radio transmission/interference, avoids private communication interception, and runs hardware-free on any CPU. [TECHINT-02].

    - **Why A is incorrect**: Incorrect: 'RTL-SDR dongles cannot read frequencies above 1 MHz.' conflicts with TECH-INT standards (TECHINT-02).
    - **Why B is incorrect**: Incorrect: 'FFTs forbid complex floating-point arrays.' conflicts with TECH-INT standards (TECHINT-02).
    - **Why C is incorrect**: Incorrect: 'Software receivers generate unlicensed RF carrier waves.' conflicts with TECH-INT standards (TECHINT-02).

## 13. `SPEC-TECH-INT-Q013` (SPEC-TECH-INT | intermediate)

[TECH-INT Technical #13] Analyzing telemetry for `TECHINT-03`: in baseband IQ processing, what advantage do complex `(I + jQ)` quadrature samples provide over real-only ADC sampling?

- **A**: Distinguishes positive vs negative frequency offsets around the tuned center frequency cleanly and preserves instantaneous phase/amplitude.
- **B**: Eliminates quantization noise bits entirely.
- **C**: Replaces antenna polarization physically.
- **D**: Decrypts WPA3 enterprise handshakes cleanly.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Distinguishes positive vs negative frequency offsets around the tuned center frequency cleanly and preserves instantaneous phase/amplitude. [TECHINT-03].

    - **Why B is incorrect**: Incorrect: 'Eliminates quantization noise bits entirely.' conflicts with TECH-INT standards (TECHINT-03).
    - **Why C is incorrect**: Incorrect: 'Replaces antenna polarization physically.' conflicts with TECH-INT standards (TECHINT-03).
    - **Why D is incorrect**: Incorrect: 'Decrypts WPA3 enterprise handshakes cleanly.' conflicts with TECH-INT standards (TECHINT-03).

## 14. `SPEC-TECH-INT-Q014` (SPEC-TECH-INT | intermediate)

[TECH-INT Technical #14] Analyzing telemetry for `TECHINT-03`: why apply window functions (e.g., Hann or Blackman-Harris) prior to computing an FFT periodogram?

- **A**: Doubles ADC bit resolution from 8 to 16 bits.
- **B**: Tapers block discontinuities cleanly to reduce spectral leakage sidelobes across adjacent bins.
- **C**: Eliminates thermal receiver noise floor physically.
- **D**: Converts FSK tones into legal JSON schemas.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Tapers block discontinuities cleanly to reduce spectral leakage sidelobes across adjacent bins. [TECHINT-03].

    - **Why A is incorrect**: Incorrect: 'Doubles ADC bit resolution from 8 to 16 bits.' conflicts with TECH-INT standards (TECHINT-03).
    - **Why C is incorrect**: Incorrect: 'Eliminates thermal receiver noise floor physically.' conflicts with TECH-INT standards (TECHINT-03).
    - **Why D is incorrect**: Incorrect: 'Converts FSK tones into legal JSON schemas.' conflicts with TECH-INT standards (TECHINT-03).

## 15. `SPEC-TECH-INT-Q015` (SPEC-TECH-INT | intermediate)

[TECH-INT Technical #15] Analyzing telemetry for `TECHINT-04`: what distinguishes Amplitude Shift Keying (ASK), Frequency Shift Keying (FSK), and Phase Shift Keying (PSK)?

- **A**: Different STIX 2.1 indicator versioning headers.
- **B**: Optical NDVI vs NDWI spectral band formulas.
- **C**: Digital symbols modulate carrier envelope magnitude (ASK), instantaneous frequency deviations (FSK), or carrier phase steps (PSK).
- **D**: Signed vs unsigned SQLite integer row IDs.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Digital symbols modulate carrier envelope magnitude (ASK), instantaneous frequency deviations (FSK), or carrier phase steps (PSK). [TECHINT-04].

    - **Why A is incorrect**: Incorrect: 'Different STIX 2.1 indicator versioning headers.' conflicts with TECH-INT standards (TECHINT-04).
    - **Why B is incorrect**: Incorrect: 'Optical NDVI vs NDWI spectral band formulas.' conflicts with TECH-INT standards (TECHINT-04).
    - **Why D is incorrect**: Incorrect: 'Signed vs unsigned SQLite integer row IDs.' conflicts with TECH-INT standards (TECHINT-04).

## 16. `SPEC-TECH-INT-Q016` (SPEC-TECH-INT | intermediate)

[TECH-INT Case Scenario #16] During a live fictional audit referencing `TECHINT-04`: why can low Signal-to-Noise Ratio (SNR) cause automated modulation classifiers to misidentify QAM as noise or lower-order PSK?

- **A**: SNR never affects higher-order constellation symbols.
- **B**: FFT frequency resolution removes amplitude distortion cleanly.
- **C**: SDR gain controls force constant 60 dB SNR.
- **D**: Additive noise smears dense constellation symbols together, collapsing higher-order phase/amplitude separation margins.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Additive noise smears dense constellation symbols together, collapsing higher-order phase/amplitude separation margins. [TECHINT-04].

    - **Why A is incorrect**: Incorrect: 'SNR never affects higher-order constellation symbols.' conflicts with TECH-INT standards (TECHINT-04).
    - **Why B is incorrect**: Incorrect: 'FFT frequency resolution removes amplitude distortion cleanly.' conflicts with TECH-INT standards (TECHINT-04).
    - **Why C is incorrect**: Incorrect: 'SDR gain controls force constant 60 dB SNR.' conflicts with TECH-INT standards (TECHINT-04).

## 17. `SPEC-TECH-INT-Q017` (SPEC-TECH-INT | intermediate)

[TECH-INT Case Scenario #17] During a live fictional audit referencing `TECHINT-05`: what legal and ethical prohibition binds wireless and SDR auditing workflows in OSINT-ATLAS?

- **A**: No intercepting private cellular/encrypted traffic, no jamming/spoofing/unauthorized transmissions, and no sensitive military band monitoring.
- **B**: Prohibiting synthetic complex cosine wave generation in Python.
- **C**: Banning FFT spectrum visualization inside Workbench.
- **D**: Requiring costly proprietary spectrum analyzers for all labs.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): No intercepting private cellular/encrypted traffic, no jamming/spoofing/unauthorized transmissions, and no sensitive military band monitoring. [TECHINT-05].

    - **Why B is incorrect**: Incorrect: 'Prohibiting synthetic complex cosine wave generation in Python.' conflicts with TECH-INT standards (TECHINT-05).
    - **Why C is incorrect**: Incorrect: 'Banning FFT spectrum visualization inside Workbench.' conflicts with TECH-INT standards (TECHINT-05).
    - **Why D is incorrect**: Incorrect: 'Requiring costly proprietary spectrum analyzers for all labs.' conflicts with TECH-INT standards (TECHINT-05).

## 18. `SPEC-TECH-INT-Q018` (SPEC-TECH-INT | intermediate)

[TECH-INT Case Scenario #18] During a live fictional audit referencing `TECHINT-06`: why record hardware gain, center frequency, sample rate, antenna orientation, and uncertainty in SigMF metadata?

- **A**: SigMF headers encrypt GPS coordinates cleanly.
- **B**: Uncalibrated SDR gains report arbitrary unreferenced dBFS magnitudes rather than absolute calibrated dBm field strength.
- **C**: ADC sample rates control SHA-256 checksum length.
- **D**: Antenna impedance converts AM into OFDM.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Uncalibrated SDR gains report arbitrary unreferenced dBFS magnitudes rather than absolute calibrated dBm field strength. [TECHINT-06].

    - **Why A is incorrect**: Incorrect: 'SigMF headers encrypt GPS coordinates cleanly.' conflicts with TECH-INT standards (TECHINT-06).
    - **Why C is incorrect**: Incorrect: 'ADC sample rates control SHA-256 checksum length.' conflicts with TECH-INT standards (TECHINT-06).
    - **Why D is incorrect**: Incorrect: 'Antenna impedance converts AM into OFDM.' conflicts with TECH-INT standards (TECHINT-06).

## 19. `SPEC-TECH-INT-Q019` (SPEC-TECH-INT | intermediate)

[TECH-INT Case Scenario #19] During a live fictional audit referencing `TECHINT-01`: when signal power rises by `+10 dB`, by what linear multiplicative factor did power increase?

- **A**: 2x (`3 dB`).
- **B**: 100x (`20 dB`).
- **C**: 10x (`10 * log10(10) = 10 dB`).
- **D**: Sqrt(10)x.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): 10x (`10 * log10(10) = 10 dB`). [TECHINT-01].

    - **Why A is incorrect**: Incorrect: '2x (`3 dB`).' conflicts with TECH-INT standards (TECHINT-01).
    - **Why B is incorrect**: Incorrect: '100x (`20 dB`).' conflicts with TECH-INT standards (TECHINT-01).
    - **Why D is incorrect**: Incorrect: 'Sqrt(10)x.' conflicts with TECH-INT standards (TECHINT-01).

## 20. `SPEC-TECH-INT-Q020` (SPEC-TECH-INT | intermediate)

[TECH-INT Case Scenario #20] During a live fictional audit referencing `TECHINT-03`: in `techint_analyze_synthetic_iq`, if `sample_rate_hz=1000.0` and `carrier_hz=250.0`, where does the clean DFT peak occur?

- **A**: 0.0 Hz DC offset exclusively.
- **B**: Aliased onto `-750 Hz` outside spectrum.
- **C**: Zero magnitude across all bins.
- **D**: Bin corresponding to `250.0 Hz` cleanly below the `500.0 Hz` Nyquist ceiling.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Bin corresponding to `250.0 Hz` cleanly below the `500.0 Hz` Nyquist ceiling. [TECHINT-03].

    - **Why A is incorrect**: Incorrect: '0.0 Hz DC offset exclusively.' conflicts with TECH-INT standards (TECHINT-03).
    - **Why B is incorrect**: Incorrect: 'Aliased onto `-750 Hz` outside spectrum.' conflicts with TECH-INT standards (TECHINT-03).
    - **Why C is incorrect**: Incorrect: 'Zero magnitude across all bins.' conflicts with TECH-INT standards (TECHINT-03).

## 21. `SPEC-TECH-INT-Q021` (SPEC-TECH-INT | intermediate)

[TECH-INT Case Scenario #21] During a live fictional audit referencing `TECHINT-01`: what happens physically when an SDR digitizes a signal exceeding half its sample rate ($f_s / 2$) without anti-aliasing filtering?

- **A**: Nyquist violation causes high-frequency energy to fold/alias falsely into baseband spectrum bins.
- **B**: Signal-to-Noise Ratio doubles automatically.
- **C**: IQ quadrature phase shifts cleanly by 360 degrees.
- **D**: GGUF weights overflow FP16 bounds.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Nyquist violation causes high-frequency energy to fold/alias falsely into baseband spectrum bins. [TECHINT-01].

    - **Why B is incorrect**: Incorrect: 'Signal-to-Noise Ratio doubles automatically.' conflicts with TECH-INT standards (TECHINT-01).
    - **Why C is incorrect**: Incorrect: 'IQ quadrature phase shifts cleanly by 360 degrees.' conflicts with TECH-INT standards (TECHINT-01).
    - **Why D is incorrect**: Incorrect: 'GGUF weights overflow FP16 bounds.' conflicts with TECH-INT standards (TECHINT-01).

## 22. `SPEC-TECH-INT-Q022` (SPEC-TECH-INT | intermediate)

[TECH-INT Case Scenario #22] During a live fictional audit referencing `TECHINT-02`: why does OSINT-ATLAS emphasize strictly receive-only architectures and synthetic SigMF IQ files for mandatory RF training?

- **A**: RTL-SDR dongles cannot read frequencies above 1 MHz.
- **B**: Avoids unlawful unauthorized radio transmission/interference, avoids private communication interception, and runs hardware-free on any CPU.
- **C**: FFTs forbid complex floating-point arrays.
- **D**: Software receivers generate unlicensed RF carrier waves.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Avoids unlawful unauthorized radio transmission/interference, avoids private communication interception, and runs hardware-free on any CPU. [TECHINT-02].

    - **Why A is incorrect**: Incorrect: 'RTL-SDR dongles cannot read frequencies above 1 MHz.' conflicts with TECH-INT standards (TECHINT-02).
    - **Why C is incorrect**: Incorrect: 'FFTs forbid complex floating-point arrays.' conflicts with TECH-INT standards (TECHINT-02).
    - **Why D is incorrect**: Incorrect: 'Software receivers generate unlicensed RF carrier waves.' conflicts with TECH-INT standards (TECHINT-02).

## 23. `SPEC-TECH-INT-Q023` (SPEC-TECH-INT | intermediate)

[TECH-INT Case Scenario #23] During a live fictional audit referencing `TECHINT-03`: in baseband IQ processing, what advantage do complex `(I + jQ)` quadrature samples provide over real-only ADC sampling?

- **A**: Eliminates quantization noise bits entirely.
- **B**: Replaces antenna polarization physically.
- **C**: Distinguishes positive vs negative frequency offsets around the tuned center frequency cleanly and preserves instantaneous phase/amplitude.
- **D**: Decrypts WPA3 enterprise handshakes cleanly.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Distinguishes positive vs negative frequency offsets around the tuned center frequency cleanly and preserves instantaneous phase/amplitude. [TECHINT-03].

    - **Why A is incorrect**: Incorrect: 'Eliminates quantization noise bits entirely.' conflicts with TECH-INT standards (TECHINT-03).
    - **Why B is incorrect**: Incorrect: 'Replaces antenna polarization physically.' conflicts with TECH-INT standards (TECHINT-03).
    - **Why D is incorrect**: Incorrect: 'Decrypts WPA3 enterprise handshakes cleanly.' conflicts with TECH-INT standards (TECHINT-03).

## 24. `SPEC-TECH-INT-Q024` (SPEC-TECH-INT | intermediate)

[TECH-INT Case Scenario #24] During a live fictional audit referencing `TECHINT-03`: why apply window functions (e.g., Hann or Blackman-Harris) prior to computing an FFT periodogram?

- **A**: Doubles ADC bit resolution from 8 to 16 bits.
- **B**: Eliminates thermal receiver noise floor physically.
- **C**: Converts FSK tones into legal JSON schemas.
- **D**: Tapers block discontinuities cleanly to reduce spectral leakage sidelobes across adjacent bins.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Tapers block discontinuities cleanly to reduce spectral leakage sidelobes across adjacent bins. [TECHINT-03].

    - **Why A is incorrect**: Incorrect: 'Doubles ADC bit resolution from 8 to 16 bits.' conflicts with TECH-INT standards (TECHINT-03).
    - **Why B is incorrect**: Incorrect: 'Eliminates thermal receiver noise floor physically.' conflicts with TECH-INT standards (TECHINT-03).
    - **Why C is incorrect**: Incorrect: 'Converts FSK tones into legal JSON schemas.' conflicts with TECH-INT standards (TECHINT-03).

## 25. `SPEC-TECH-INT-Q025` (SPEC-TECH-INT | advanced)

[TECH-INT Advanced Judgment #25] Resolving ambiguous evidence under `TECHINT-04`: what distinguishes Amplitude Shift Keying (ASK), Frequency Shift Keying (FSK), and Phase Shift Keying (PSK)?

- **A**: Digital symbols modulate carrier envelope magnitude (ASK), instantaneous frequency deviations (FSK), or carrier phase steps (PSK).
- **B**: Different STIX 2.1 indicator versioning headers.
- **C**: Optical NDVI vs NDWI spectral band formulas.
- **D**: Signed vs unsigned SQLite integer row IDs.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Digital symbols modulate carrier envelope magnitude (ASK), instantaneous frequency deviations (FSK), or carrier phase steps (PSK). [TECHINT-04].

    - **Why B is incorrect**: Incorrect: 'Different STIX 2.1 indicator versioning headers.' conflicts with TECH-INT standards (TECHINT-04).
    - **Why C is incorrect**: Incorrect: 'Optical NDVI vs NDWI spectral band formulas.' conflicts with TECH-INT standards (TECHINT-04).
    - **Why D is incorrect**: Incorrect: 'Signed vs unsigned SQLite integer row IDs.' conflicts with TECH-INT standards (TECHINT-04).

## 26. `SPEC-TECH-INT-Q026` (SPEC-TECH-INT | advanced)

[TECH-INT Advanced Judgment #26] Resolving ambiguous evidence under `TECHINT-04`: why can low Signal-to-Noise Ratio (SNR) cause automated modulation classifiers to misidentify QAM as noise or lower-order PSK?

- **A**: SNR never affects higher-order constellation symbols.
- **B**: Additive noise smears dense constellation symbols together, collapsing higher-order phase/amplitude separation margins.
- **C**: FFT frequency resolution removes amplitude distortion cleanly.
- **D**: SDR gain controls force constant 60 dB SNR.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Additive noise smears dense constellation symbols together, collapsing higher-order phase/amplitude separation margins. [TECHINT-04].

    - **Why A is incorrect**: Incorrect: 'SNR never affects higher-order constellation symbols.' conflicts with TECH-INT standards (TECHINT-04).
    - **Why C is incorrect**: Incorrect: 'FFT frequency resolution removes amplitude distortion cleanly.' conflicts with TECH-INT standards (TECHINT-04).
    - **Why D is incorrect**: Incorrect: 'SDR gain controls force constant 60 dB SNR.' conflicts with TECH-INT standards (TECHINT-04).

## 27. `SPEC-TECH-INT-Q027` (SPEC-TECH-INT | advanced)

[TECH-INT Advanced Judgment #27] Resolving ambiguous evidence under `TECHINT-05`: what legal and ethical prohibition binds wireless and SDR auditing workflows in OSINT-ATLAS?

- **A**: Prohibiting synthetic complex cosine wave generation in Python.
- **B**: Banning FFT spectrum visualization inside Workbench.
- **C**: No intercepting private cellular/encrypted traffic, no jamming/spoofing/unauthorized transmissions, and no sensitive military band monitoring.
- **D**: Requiring costly proprietary spectrum analyzers for all labs.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): No intercepting private cellular/encrypted traffic, no jamming/spoofing/unauthorized transmissions, and no sensitive military band monitoring. [TECHINT-05].

    - **Why A is incorrect**: Incorrect: 'Prohibiting synthetic complex cosine wave generation in Python.' conflicts with TECH-INT standards (TECHINT-05).
    - **Why B is incorrect**: Incorrect: 'Banning FFT spectrum visualization inside Workbench.' conflicts with TECH-INT standards (TECHINT-05).
    - **Why D is incorrect**: Incorrect: 'Requiring costly proprietary spectrum analyzers for all labs.' conflicts with TECH-INT standards (TECHINT-05).

## 28. `SPEC-TECH-INT-Q028` (SPEC-TECH-INT | advanced)

[TECH-INT Advanced Judgment #28] Resolving ambiguous evidence under `TECHINT-06`: why record hardware gain, center frequency, sample rate, antenna orientation, and uncertainty in SigMF metadata?

- **A**: SigMF headers encrypt GPS coordinates cleanly.
- **B**: ADC sample rates control SHA-256 checksum length.
- **C**: Antenna impedance converts AM into OFDM.
- **D**: Uncalibrated SDR gains report arbitrary unreferenced dBFS magnitudes rather than absolute calibrated dBm field strength.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Uncalibrated SDR gains report arbitrary unreferenced dBFS magnitudes rather than absolute calibrated dBm field strength. [TECHINT-06].

    - **Why A is incorrect**: Incorrect: 'SigMF headers encrypt GPS coordinates cleanly.' conflicts with TECH-INT standards (TECHINT-06).
    - **Why B is incorrect**: Incorrect: 'ADC sample rates control SHA-256 checksum length.' conflicts with TECH-INT standards (TECHINT-06).
    - **Why C is incorrect**: Incorrect: 'Antenna impedance converts AM into OFDM.' conflicts with TECH-INT standards (TECHINT-06).

## 29. `SPEC-TECH-INT-Q029` (SPEC-TECH-INT | advanced)

[TECH-INT Advanced Judgment #29] Resolving ambiguous evidence under `TECHINT-01`: when signal power rises by `+10 dB`, by what linear multiplicative factor did power increase?

- **A**: 10x (`10 * log10(10) = 10 dB`).
- **B**: 2x (`3 dB`).
- **C**: 100x (`20 dB`).
- **D**: Sqrt(10)x.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): 10x (`10 * log10(10) = 10 dB`). [TECHINT-01].

    - **Why B is incorrect**: Incorrect: '2x (`3 dB`).' conflicts with TECH-INT standards (TECHINT-01).
    - **Why C is incorrect**: Incorrect: '100x (`20 dB`).' conflicts with TECH-INT standards (TECHINT-01).
    - **Why D is incorrect**: Incorrect: 'Sqrt(10)x.' conflicts with TECH-INT standards (TECHINT-01).

## 30. `SPEC-TECH-INT-Q030` (SPEC-TECH-INT | advanced)

[TECH-INT Advanced Judgment #30] Resolving ambiguous evidence under `TECHINT-03`: in `techint_analyze_synthetic_iq`, if `sample_rate_hz=1000.0` and `carrier_hz=250.0`, where does the clean DFT peak occur?

- **A**: 0.0 Hz DC offset exclusively.
- **B**: Bin corresponding to `250.0 Hz` cleanly below the `500.0 Hz` Nyquist ceiling.
- **C**: Aliased onto `-750 Hz` outside spectrum.
- **D**: Zero magnitude across all bins.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Bin corresponding to `250.0 Hz` cleanly below the `500.0 Hz` Nyquist ceiling. [TECHINT-03].

    - **Why A is incorrect**: Incorrect: '0.0 Hz DC offset exclusively.' conflicts with TECH-INT standards (TECHINT-03).
    - **Why C is incorrect**: Incorrect: 'Aliased onto `-750 Hz` outside spectrum.' conflicts with TECH-INT standards (TECHINT-03).
    - **Why D is incorrect**: Incorrect: 'Zero magnitude across all bins.' conflicts with TECH-INT standards (TECHINT-03).

