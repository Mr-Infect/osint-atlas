# module-11-questions

Total verified original practice questions: **40**.
Run interactively via CLI: `.venv/bin/osint-exam --module 11-wireless-and-technical-osint --count 10`.

## 1. `M11-Q001` (GOSI-OBJ-05 | beginner)

What is the exact physical relationship linking speed of light `c`, frequency `f`, and wavelength `lambda` in free space?

- **A**: `lambda = c * f`.
- **B**: `lambda = c / f`.
- **C**: `lambda = f / c^2`.
- **D**: `lambda = 10 * log10(f)`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Higher carrier frequencies correspond linearly to shorter wavelengths (`~12.2 cm` at `2.45 GHz`).

    - **Why A is incorrect**: Multiplies rather than dividing.
    - **Why C is incorrect**: Dimensionally incorrect.
    - **Why D is incorrect**: Decibel logarithmic formula, not wavelength.

## 2. `M11-Q002` (GOSI-OBJ-05 | beginner)

On the logarithmic dBm power scale, what milliwatt value equals exactly `0 dBm`?

- **A**: `0 mW`.
- **B**: `1 mW`.
- **C**: `10 mW`.
- **D**: `1000 mW`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    `P_dBm = 10 * log10(1 mW) = 0 dBm`; `+30 dBm` equals `1000 mW` (`1 W`).

    - **Why A is incorrect**: Logarithm of zero is undefined (-infinity dBm).
    - **Why C is incorrect**: `10 mW` equals `+10 dBm`.
    - **Why D is incorrect**: `1000 mW` equals `+30 dBm`.

## 3. `M11-Q003` (GOSI-OBJ-05 | intermediate)

In Free-Space Path Loss (FSPL), doubling the distance `d` between transmitter and receiver in open air decreases ideal received power by approximately how many decibels?

- **A**: `2 dB`.
- **B**: `6 dB` (`20 * log10(2)`).
- **C**: `20 dB`.
- **D**: `30 dB`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Inverse-square spherical spreading yields `20 * log10(2) ~= 6.02 dB` loss per distance doubling.

    - **Why A is incorrect**: Underestimates inverse-square spreading.
    - **Why C is incorrect**: Tenfold distance increase causes 20 dB loss.
    - **Why D is incorrect**: Overestimates ideal free-space attenuation.

## 4. `M11-Q004` (GOSI-OBJ-05 | intermediate)

Why can a complex Quadrature SDR (`I + jQ`) resolve a `-240 kHz` tone below center frequency `Fc` distinctly from a `+240 kHz` tone above `Fc`, whereas a single real ADC collapses them together?

- **A**: Quadrature sampling captures 90-degree phase sign information encoding positive vs negative complex frequency rotation.
- **B**: Real ADCs do not run on USB 3.0.
- **C**: Negative frequencies travel slower than light.
- **D**: Sine mixers strip antennas.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Complex conjugate symmetry forces real signals' `-f` and `+f` spectra to overlap; separate `I` and `Q` orthogonality breaks that symmetry cleanly.

    - **Why B is incorrect**: Bus type is irrelevant.
    - **Why C is incorrect**: Negative baseband offsets are mathematical signed frequency shifts around `Fc`.
    - **Why D is incorrect**: Hardware mixers operate prior to ADC.

## 5. `M11-Q005` (GOSI-OBJ-05 | intermediate)

What happens when a strong nearby transmitter falls OUTSIDE a SDR's Nyquist bandwidth (`Fs`) with inadequate analog front-end anti-aliasing filtering?

- **A**: Aliasing folds out-of-band energy back inside the displayed baseband waterfall as phantom false signals.
- **B**: FFT converts into OpenPGP.
- **C**: Wireshark removes SSID tags.
- **D**: dBm turns negative automatically.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Aliasing mirrors signals exceeding Nyquist limits back across baseband unless analog bandpass filters attenuate them before sampling.

    - **Why B is incorrect**: Unrelated.
    - **Why C is incorrect**: PCAP tools operate at Layer 2.
    - **Why D is incorrect**: Sign of dBm depends on `1 mW` reference.

## 6. `M11-Q006` (GOSI-OBJ-05 | beginner)

For an 8-bit SDR ADC (such as RTL-SDR), what is its theoretical maximum ideal quantization Signal-to-Quantization-Noise Ratio (`6.02*N + 1.76 dB`)?

- **A**: `~12 dB`.
- **B**: `~50 dB`.
- **C**: `~98 dB`.
- **D**: `~150 dB`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    `6.02 * 8 + 1.76 = 49.92 dB`; strong adjacent FM/TV towers can overload 8-bit stages unless gain is managed carefully.

    - **Why A is incorrect**: Far too low.
    - **Why C is incorrect**: Typical of 16-bit ADCs.
    - **Why D is incorrect**: Typical of 24-bit audio ADCs.

## 7. `M11-Q007` (GOSI-OBJ-05 | intermediate)

An SDR records complex IQ at `Fs = 1,024,000 Hz` and `osint-fft` runs a `1024`-point FFT. What is the exact Resolution Bandwidth (`RBW` / bin spacing)?

- **A**: `1000 Hz` (`1 kHz` per bin).
- **B**: `10 Hz`.
- **C**: `1024 kHz`.
- **D**: `512 Hz`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `RBW = Fs / N = 1,024,000 / 1024 = 1000 Hz`, confirmed directly in `osint-fft` output.

    - **Why B is incorrect**: Requires N = 102,400.
    - **Why C is incorrect**: Total Nyquist span, not per-bin RBW.
    - **Why D is incorrect**: Requires N = 2000.

## 8. `M11-Q008` (GOSI-OBJ-05 | intermediate)

Why does applying a smooth Hann window function prior to computing an FFT prevent strong narrowband CW signals from hiding weak nearby transmitters?

- **A**: Tapering edges smoothly to zero eliminates discontinuous periodic jumps, slashing spectral sidelobe leakage across adjacent FFT bins.
- **B**: Windowing boosts RF transmit power by 20 dB.
- **C**: Hann windows turn AM into FSK.
- **D**: Windowing removes the need for antennas.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Rectangular unweighted slices suffer `-13 dB` first-sidelobe ringing; Hann tapers drop sidelobes below `-31 dB` cleanly.

    - **Why B is incorrect**: Receive DSP does not transmit.
    - **Why C is incorrect**: Modulation stays unchanged.
    - **Why D is incorrect**: DSP acts only after capture.

## 9. `M11-Q009` (GOSI-OBJ-05 | intermediate)

If an analyst sees a razor-sharp permanent single-bin spike sitting exactly at `0 Hz` offset (`Fc`) regardless of what frequency the Zero-IF SDR tunes to, what is the likeliest explanation?

- **A**: A secret alien beacon following every tuning step.
- **B**: ADC/mixer DC offset imperfection inherent to direct-conversion (Zero-IF) architectures rather than a genuine external transmitter.
- **C**: BLE channel 37 interference.
- **D**: Wi-Fi beacon frame.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Direct-conversion hardware self-mixes LO leakage into DC `0 Hz`; tuning slightly off-center (`offset tuning`) verifies whether a signal stays real in RF space or glued to `0 Hz` baseband.

    - **Why A is incorrect**: Tuning offset moves real signals across bins while hardware DC remains stuck at `0 Hz`.
    - **Why C is incorrect**: BLE sits fixed at `2402 MHz`.
    - **Why D is incorrect**: Wi-Fi uses wideband 20+ MHz OFDM channels.

## 10. `M11-Q010` (GOSI-OBJ-05 | beginner)

Which SigMF file pair separates immutable raw sample arrays from JSON capture descriptions, SHA-512 verification checksums, and frequency annotations?

- **A**: `.sigmf-data` and `.sigmf-meta`.
- **B**: `.exe` and `.dll`.
- **C**: `.html` and `.css`.
- **D**: `.torrc` and `.onion`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Splitting raw binary IQ from human-readable JSON metadata guarantees clean preservation across GNU Radio, SDR++, Python, and `osint-iq`.

    - **Why B is incorrect**: Windows binaries.
    - **Why C is incorrect**: Web markup.
    - **Why D is incorrect**: Tor files.

## 11. `M11-Q011` (GOSI-OBJ-05 | intermediate)

Which modulation family encodes digital binary data cleanly by shifting a carrier between discrete upper and lower frequencies (`Mark` and `Space`) while maintaining constant envelope amplitude?

- **A**: Frequency Shift Keying (FSK).
- **B**: Amplitude Modulation (AM).
- **C**: On-Off Keying (OOK).
- **D**: Single Sideband (SSB).

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    FSK preserves constant envelope making it resilient to non-linear power amplifiers and simple FM discriminators.

    - **Why B is incorrect**: Modulates amplitude.
    - **Why C is incorrect**: Switches carrier power on/off cleanly.
    - **Why D is incorrect**: Analog voice compression.

## 12. `M11-Q012` (GOSI-OBJ-03 | beginner)

Which public unencrypted maritime and aviation radio telemetry broadcasts are routinely observed legally in many jurisdictions to corroborate open vessel/flight movements?

- **A**: AIS (`161.975 / 162.025 MHz`) and ADS-B (`1090 MHz`).
- **B**: Private encrypted cellular LTE VoLTE calls.
- **C**: Closed proprietary military tactical encrypted nets.
- **D**: Private police encrypted trunked dispatch channels.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    AIS and ADS-B broadcast intentional unencrypted public safety positioning beacons; passive OSINT strictly avoids decrypting restricted/private channels.

    - **Why B is incorrect**: Private cellular comms are protected and encrypted.
    - **Why C is incorrect**: Restricted/encrypted communications are off-limits.
    - **Why D is incorrect**: Encrypted public safety comms are excluded.

## 13. `M11-Q013` (GOSI-OBJ-03 | intermediate)

When using ADS-B `1090 MHz` open telemetry in transport verification, why must analysts still treat single aircraft tracks cautiously?

- **A**: ADS-B transmits unauthenticated cleartext aircraft self-reported telemetry, subject to GPS interference, missing coverage zones, and misconfigured/spoofed transponders.
- **B**: ADS-B encrypts every packet with Ed25519.
- **C**: ADS-B operates underwater.
- **D**: ADS-B automatically transmits passenger passports.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Lack of cryptographic authentication on standard 1090ES ADS-B means independent radar/registry corroboration strengthens verification.

    - **Why B is incorrect**: Standard ADS-B 1090ES messages carry no cryptographic signature.
    - **Why C is incorrect**: VHF/UHF attenuates immediately in seawater.
    - **Why D is incorrect**: Broadcasts airframe ICAO hex, altitude, velocity, and squawk—not passenger lists.

## 14. `M11-Q014` (GOSI-OBJ-05 | beginner)

In IEEE 802.11 Wi-Fi frames, which Frame Control `Type` (`2-bit` field) encompasses Beacons and Probe Requests?

- **A**: Type `0` (Management frames).
- **B**: Type `1` (Control RTS/CTS).
- **C**: Type `2` (Encrypted Data payload).
- **D**: Type `3` (Reserved).

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Even on WPA3-Enterprise encrypted networks, Management (`Type 0`) BSSID and SSID capability headers broadcast openly to allow scanning/association.

    - **Why B is incorrect**: Handles medium access timing (`ACK`).
    - **Why C is incorrect**: Carries upper-layer IP traffic.
    - **Why D is incorrect**: Reserved/extension.

## 15. `M11-Q015` (GOSI-OBJ-02 | intermediate)

What specific bit inside the first byte of a 48-bit MAC address (`byte0`) indicates a **locally administered** (typically privacy-randomized) address vs a **globally unique** IEEE vendor OUI?

- **A**: Bit `1` (`0x02` — the `U/L` bit).
- **B**: Bit `7` (`0x80`).
- **C**: The last byte (`byte5`).
- **D**: CRC-32 trailer.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `(raw[0] & 0x02) != 0` sets the second hex digit of octet 0 into `{2, 3, 6, 7, a, b, e, f}`, warning analysts NEVER to resolve vendor names or assume persistent device identity!

    - **Why B is incorrect**: MSB of byte 0 has no U/L meaning.
    - **Why C is incorrect**: Last octet is NIC-specific.
    - **Why D is incorrect**: Trailer validates frame FCS.

## 16. `M11-Q016` (GOSI-OBJ-02 | intermediate)

Inspecting MAC `da:10:20:30:40:01` observed inside `osint-wifi` output, what does the second hex character `'a'` (`0xda & 0x02 == 0x02`) immediately tell the investigator?

- **A**: It is a globally unique Apple iPhone serial MAC.
- **B**: It is locally administered (`U/L = 1`), meaning it is likely a randomized probe address unsuitable for OUI vendor lookup or cross-day person counting.
- **C**: It is a broadcast address.
- **D**: It proves WPA3-SAE is compromised.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Binary `0xda = 11011010`: bit 1 (`0x02`) is set (`1`) and bit 0 multicast (`0x01`) is `0` (unicast locally administered).

    - **Why A is incorrect**: Wait: global OUI addresses keep bit 1 clear (`{0,1,4,5,8,9,c,d}` as second nibble).
    - **Why C is incorrect**: Broadcast is `ff:ff:ff:ff:ff:ff`.
    - **Why D is incorrect**: Randomization protects scanning privacy independently of WPA3.

## 17. `M11-Q017` (GOSI-OBJ-05 | intermediate)

In `osint-wifi` output for `synth_80211_capture.pcap`, `Corp-Guest-Test` appears under `ssid_multi_bssid_collisions` with both `00:11:22:33:44:55` (Channel 6, Global) and `02:aa:bb:cc:dd:01` (Channel 11, Local). What enterprise audit concern does this raise?

- **A**: A confirmed external Russian state actor.
- **B**: Potential unauthorized Rogue AP / Evil Twin / unapproved test lab device advertising the corporate SSID on a non-standard locally administered MAC (`02:...`) requiring physical/switch-port inventory check.
- **C**: FFT resolution bandwidth is set too low.
- **D**: BLE Channel 37 crashed.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Seeing a company SSID advertised outside its registered vendor OUI range (`02:...` locally administered) warrants authorized on-site verification for rogue APs.

    - **Why A is incorrect**: Attribution cannot jump from one local AP MAC.
    - **Why C is incorrect**: PCAP Layer-2 finding unrelated to FFT RBW.
    - **Why D is incorrect**: Distinct 2.4 GHz channel/protocol.

## 18. `M11-Q018` (GOSI-OBJ-05 | beginner)

Why did Bluetooth Low Energy (BLE) place primary advertising channels `37 (2402 MHz)`, `38 (2426 MHz)`, and `39 (2480 MHz)` at those exact frequencies?

- **A**: To avoid overlapping the heavy center traffic of non-overlapping Wi-Fi channels `1, 6, and 11` in the `2.4 GHz` ISM band.
- **B**: Because Bluetooth cannot operate below 2.4 GHz or above 2.5 GHz on Channel 1.
- **C**: To jam emergency services.
- **D**: To comply with Tor v3 spec.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Placing channels 37/38/39 in the quiet spectral gaps between Wi-Fi 1, 6, and 11 improves advertising reliability.

    - **Why B is incorrect**: BLE uses 40 channels spanning 2402–2480 MHz.
    - **Why C is incorrect**: Coexistence minimizes interference.
    - **Why D is incorrect**: Unrelated.

## 19. `M11-Q019` (GOSI-OBJ-03 | intermediate)

A public WiGLE-like wardriving query locates corporate SSID `MetroShuttle-WiFi` across 9 disjoint neighborhoods over a 3-hour window (`Case Study CS-11-01`). What non-stationary explanation prevents false multi-branch conclusions?

- **A**: The corporate HQ physically teleported.
- **B**: The BSSID belongs to a mobile cellular-backhaul router mounted inside a moving transit shuttle bus or delivery vehicle.
- **C**: GPS satellites inverted latitude signs every 20 minutes.
- **D**: 802.11 routers amplify range to 30 km reliably.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Mobile hotspots inside vehicles/trains/aircraft distort static wardriving maps dramatically if treated as fixed buildings.

    - **Why A is incorrect**: Impossible.
    - **Why C is incorrect**: GPS signs remain accurate.
    - **Why D is incorrect**: Standard Wi-Fi ERP covers tens of meters, not 30 km.

## 20. `M11-Q020` (GOSI-OBJ-05 | intermediate)

Why can single-receiver Received Signal Strength Indicator (`RSSI`, e.g., `-78 dBm`) fail to predict exact distance within even `+/- 30 meters` inside urban office interiors?

- **A**: Brick walls, elevator shafts, glass reflections (multipath constructive/destructive fading), body absorption, and variable vendor TX power distort RSSI non-linearly.
- **B**: RSSI increases linearly with frequency squared.
- **C**: Wi-Fi switches off beacons inside buildings.
- **D**: macOS blocks RSSI math.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Indoor multipath variance reaches `15–25 dB`, turning naive single-sensor RSSI circles unreliable for narrow geolocation.

    - **Why B is incorrect**: Inverse-square depends on path distance + walls + antenna gain, not simple linear rise.
    - **Why C is incorrect**: Beacons remain continuous.
    - **Why D is incorrect**: Physics governs airwaves independently of OS.

## 21. `M11-Q021` (GOSI-OBJ-05 | intermediate)

For students on 4 GB RAM machines learning RF signal analysis completely safely without risking unlawful accidental RF transmission, which hardware choice vs workflow fits best?

- **A**: Mandatory HackRF One transmitting with max PA gain at `433 MHz`.
- **B**: Zero-cost offline SigMF archives (`osint-iq`, `osint-fft`, GNU Radio/SDR++ file source) first, with an inexpensive RX-only `RTL-SDR` dongle strictly if physical VHF/UHF reception is desired.
- **C**: Modifying airport radar domes.
- **D**: Purchasing military jamming pods.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    RTL-SDR hardware is physically incapable of transmitting (`RX-only`), and offline SigMF files run everywhere with `$0` hardware.

    - **Why A is incorrect**: Blind transmission risks severe legal/interference penalties.
    - **Why C is incorrect**: Illegal and unsafe.
    - **Why D is incorrect**: Illegal.

## 22. `M11-Q022` (GOSI-OBJ-05 | intermediate)

How do synchronized multi-receiver `TDoA` (Time Difference of Arrival) arrays localize a steady transmitter far more accurately outdoors than simple RSSI loudness comparisons?

- **A**: By measuring picosecond/nanosecond propagation arrival time deltas (`delta_d = c * delta_t`) across GPS-synchronized stations along hyperbolic intersections, independent of fluctuations in TX amplitude.
- **B**: By scanning MAC addresses inside FM radio.
- **C**: By sending deauthentication packets.
- **D**: By checking WHOIS DNS TXT strings.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Time-of-flight geometry resists unknown TX power settings and amplitude fading far better than RSSI loudness.

    - **Why B is incorrect**: FM voice lacks MAC addresses.
    - **Why C is incorrect**: Passive arrays do not transmit deauth frames.
    - **Why D is incorrect**: RF timing has no DNS relation.

## 23. `M11-Q023` (GOSI-OBJ-05 | intermediate)

When troubleshooting a physical USB RTL-SDR dongle inside Windows 11 + WSL2 Ubuntu (`usbipd-win`), why does `osint-iq` / `osint-fft` analyzing `.sigmf-meta` offline captures remain the reliable fallback?

- **A**: USB virtualization overhead and ring-buffer overruns in WSL2 drop live high-sample-rate IQ packets, whereas deterministic SigMF files guarantee exact reproducible lab output.
- **B**: WSL2 disables Python `math.sin`.
- **C**: Ubuntu lacks TCP/IP stacks.
- **D**: SigMF files bypass all OS filesystems.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Offline SigMF captures remove flaky VM USB latency from analytical verification.

    - **Why B is incorrect**: Python standard math works identically inside WSL2.
    - **Why C is incorrect**: WSL2 ships full networking.
    - **Why D is incorrect**: SigMF reads normal files.

## 24. `M11-Q024` (GOSI-OBJ-06 | intermediate)

If a dark web poster claims an adversary operates 'a rogue cell tower outside your office' solely because an employee saw 1 bar of LTE signal indoors, how should an analyst assess this?

- **A**: Escalate immediately to federal arrest teams.
- **B**: Grade claim credibility very low unless corroborated by authorized carrier/RF engineering telemetry; low signal bars normally stem from building shielding, tower handoffs, or congestion.
- **C**: Build a personal rogue IMSI catcher to retaliate.
- **D**: Shut off hospital power.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Mundane cellular RF fading causes low bars constantly; never launch unauthorized active RF countermeasures (`IMSI catchers` are illegal for unlicensed private actors).

    - **Why A is incorrect**: Premature panic without technical evidence.
    - **Why C is incorrect**: Illegal rogue cellular base station interference.
    - **Why D is incorrect**: Absurd overreaction.

## 25. `M11-Q025` (GOSI-OBJ-05 | intermediate)

What important operational safeguard distinguishes authorized HackRF One lab usage from RTL-SDR usage?

- **A**: HackRF supports half-duplex transmit (`hackrf_transfer -t`), so researchers MUST keep TX power disabled, terminate TX ports cleanly into a 50-ohm dummy load or licensed band shield, and verify receive-only flags.
- **B**: HackRF receives only DC 0 Hz.
- **C**: RTL-SDR transmits up to 100 Watts.
- **D**: HackRF cannot open SigMF files.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Transceivers create inadvertent spurious RF emission risks if miscommanded.

    - **Why B is incorrect**: HackRF spans `1 MHz–6 GHz`.
    - **Why C is incorrect**: RTL-SDR hardware has no transmit circuit.
    - **Why D is incorrect**: SigMF converts cleanly via Python or GNU Radio.

## 26. `M11-Q026` (GOSI-OBJ-05 | intermediate)

In BLE privacy engineering, what prevents static long-term passive tracking of modern smartphones via their `2.4 GHz` Bluetooth advertising beacons?

- **A**: Resolvable Private Addresses (RPAs) encrypted with a rotated Identity Resolving Key (IRK) shared solely with paired devices.
- **B**: Changing BLE to 900 GHz.
- **C**: Turning off RAM.
- **D**: Sending OpenPGP signatures in every packet.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Randomizing BLE MACs every ~15 minutes blocks naive static BSSID-style tracking unless the observer holds the paired device's secret IRK.

    - **Why B is incorrect**: BLE operates in `2.4 GHz` ISM.
    - **Why C is incorrect**: Unrelated.
    - **Why D is incorrect**: Advertising packets are 31-byte payloads without PGP.

## 27. `M11-Q027` (GOSI-OBJ-05 | beginner)

Why do `802.11` Probe Request frames (`Subtype 4`) historically raise privacy concerns on older non-randomized client drivers?

- **A**: Active probing periodically broadcasts a Preferred Network List (PNL) containing previously visited SSID names like `Hotel-X` or `Home-Net` in plaintext.
- **B**: Probe Requests transmit the Wi-Fi WPA2 PSK passphrase.
- **C**: Probe Requests overwrite AP firmware remotely.
- **D**: Probe Requests reveal browser passwords.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Directed probe frames leak past SSID associations unless suppressed by modern OS wildcard probing (`""`) + MAC randomization.

    - **Why B is incorrect**: PSKs are never broadcast in probe requests.
    - **Why C is incorrect**: Client scanning frames do not flash AP firmware.
    - **Why D is incorrect**: Layer-2 wireless management is isolated from HTTPS/browser passwords.

## 28. `M11-Q028` (GOSI-OBJ-05 | intermediate)

What happens in `.sigmf-meta` validation (`osint-iq`) if an analyst modifies a single byte inside `.sigmf-data` without updating `core:sha512`?

- **A**: Silent rounding occurs.
- **B**: `read_sigmf_iq` immediately raises `ValueError: SigMF core:sha512 integrity check failed`, alerting the analyst to tampering or disk corruption.
- **C**: Sample rate doubles automatically.
- **D**: Python repairs the byte.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Cryptographic sidecar hashing guarantees bit-level evidence integrity identically to `.tar` manifest verification.

    - **Why A is incorrect**: Hash checks fail loudly rather than proceeding silently.
    - **Why C is incorrect**: Metadata stays constant.
    - **Why D is incorrect**: Forward error correction is absent from raw SigMF arrays.

## 29. `M11-Q029` (GOSI-OBJ-05 | intermediate)

In complex `cf32_le` IQ captures, how many bytes on disk correspond to `1024` complex samples (`I` float32 + `Q` float32)?

- **A**: `4,096` bytes (`4` per sample).
- **B**: `8,192` bytes (`8` bytes per complex sample = `4B I + 4B Q`).
- **C**: `2,048` bytes (`2` per sample).
- **D**: `16,384` bytes.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    IEEE 754 `float32` occupies 4 bytes each for `I` and `Q`, totaling 8 bytes/sample (`16,384` bytes for `2048` samples in `synth_ism_433mhz.sigmf-data`).

    - **Why A is incorrect**: Half the complex size (real-only float32).
    - **Why C is incorrect**: Complex 8-bit int (`ci8`).
    - **Why D is incorrect**: `2048` complex float32 samples, not `1024`.

## 30. `M11-Q030` (GOSI-OBJ-05 | intermediate)

What does Crest Factor (`peak_dB - rms_dB`) measured by `osint-iq` help an RF analyst distinguish between a clean single continuous-wave (CW) sine carrier and multi-carrier OFDM / pulsed signals?

- **A**: A pure unit-amplitude complex exponential `e^{j*omega*t}` has constant instantaneous magnitude (`crest factor ~= 0 dB`), whereas multi-tone/OFDM/pulsed waveforms exhibit higher peak-to-average power ratio (`crest > 3 dB`).
- **B**: Crest factor reveals GPS street coordinates.
- **C**: Crest factor measures Wi-Fi SSID length.
- **D**: Pure noise has 0 dB crest factor.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Adding a pulsed `-240 kHz` burst and noise atop a `+125 kHz` carrier raises `crest_factor_db` to `~3.8 dB` (`synth_ism_433mhz`), signaling multi-component modulation.

    - **Why B is incorrect**: Amplitude ratio metric has no geospatial component.
    - **Why C is incorrect**: Unrelated.
    - **Why D is incorrect**: Gaussian noise exhibits high instantaneous peaks (`~10–12 dB`).

## 31. `M11-Q031` (GOSI-OBJ-05 | intermediate)

Why can `osint-fft` require `N_fft` to be an exact power of two (`1024`, `2048`, `4096`) when running its fast Cooley-Tukey radix-2 solver cleanly in pure Python?

- **A**: Radix-2 divide-and-conquer recursively halves even and odd indices (`O(N log N)` instead of `O(N^2)` naive DFT), requiring `2^k` buffer sizing (padding zeros if needed).
- **B**: Because `2^10` is maximum memory in Python.
- **C**: Radio waves only exist in powers of two.
- **D**: SVG monitors only support 1024 pixels.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Splitting even/odd sub-arrays cuts a `4096`-point DFT from `~16.7 million` operations down to `~49,000` complex operations cleanly in pure stdlib Python!

    - **Why B is incorrect**: Python allocates multi-GB lists if RAM permits.
    - **Why C is incorrect**: Physical phenomena are continuous.
    - **Why D is incorrect**: SVG renders vector paths at arbitrary resolution.

## 32. `M11-Q032` (GOSI-OBJ-05 | intermediate)

In an offline Wi-Fi capture, you observe an Access Point advertising `WPA2-Personal / TKIP` alongside an employee corporate SSID. From a defensive technical audit standpoint, why flag `TKIP`?

- **A**: TKIP (`RC4`) is deprecated by Wi-Fi Alliance / IEEE 802.11 due to known cryptographic weaknesses; defenders should migrate to WPA3-SAE or WPA2-AES (`CCMP`) with Protected Management Frames (`PMF`).
- **B**: TKIP disables RF propagation completely.
- **C**: TKIP prevents MAC randomization.
- **D**: TKIP encrypts Tor traffic cleanly.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Management beacon RSN Information Elements expose legacy ciphers without touching any client data payloads.

    - **Why B is incorrect**: Operates normally over airwaves.
    - **Why C is incorrect**: Client MAC policy is client-side.
    - **Why D is incorrect**: Link-layer cipher only.

## 33. `M11-Q033` (GOSI-OBJ-06 | intermediate)

During an authorized campus wireless audit, Kismet detects an unauthorized Evil Twin AP mimicking `Corp-Guest-Test` (`02:aa:bb:cc:dd:01`). Which lawful containment path must an OSINT analyst recommend rather than running unauthorized over-the-air deauthentication jamming?

- **A**: Locate and disconnect the unauthorized switch port / rogue access point physically via internal NAC/switch-port MAC tables and WIDS remediation workflows.
- **B**: Flood the entire campus 2.4 GHz band continuously with spoofed deauthentication frames targeting all student laptops.
- **C**: Cut building mains power without notice.
- **D**: Publish all student MACs publicly.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Unauthorized RF jamming / blanket deauthentication disrupts innocent bystanders and violates FCC/national anti-jamming statutes; wire-side port shutdown or physical removal is lawful and surgical.

    - **Why B is incorrect**: FCC enforcement treats malicious deauth flooding as illegal intentional RF interference.
    - **Why C is incorrect**: Unnecessary disruption.
    - **Why D is incorrect**: Unrelated and harmful.

## 34. `M11-Q034` (GOSI-OBJ-05 | intermediate)

When exporting a fast panoramic spectral view on a headless Linux CI server or 4 GB RAM laptop without installing heavyweight GUI toolkits, which OSINT-ATLAS command produces an interactive-scale vector chart directly?

- **A**: `.venv/bin/osint-fft capture.sigmf-meta --svg out.svg`.
- **B**: `wireshark --gui-3d`.
- **C**: `gnu-radio --no-python`.
- **D**: `exiftool capture.sigmf-data`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `osint-fft --svg` computes FFT peaks and emits a lightweight standalone `<svg>` cleanly with zero GUI or C-extension dependencies.

    - **Why B is incorrect**: Invalid CLI syntax; GUI heavy.
    - **Why C is incorrect**: GNU Radio relies heavily on Python + Qt for flowgraph UIs.
    - **Why D is incorrect**: ExifTool parses image/PDF tags, not IQ arrays.

## 35. `M11-Q035` (GOSI-OBJ-03 | intermediate)

How does `Case Study CS-11-01` illustrate confirmation bias in wireless OSINT geolocation?

- **A**: The analyst saw two wardriving dots near a competitor's warehouse and stopped checking timestamps, missing that a city transit bus carrying that mobile router drove through multiple districts all afternoon.
- **B**: The analyst refused to convert hex to binary.
- **C**: The analyst ran too many FFT bins.
- **D**: The analyst rotated OpenPGP subkeys.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Always verify spatial mobility over time before mapping a BSSID to a stationary legal entity or residence.

    - **Why B is incorrect**: Math wasn't the issue; temporal movement correlation was.
    - **Why C is incorrect**: PCAP analysis used Layer-2 frames, not FFT.
    - **Why D is incorrect**: Unrelated.

## 36. `M11-Q036` (GOSI-OBJ-05 | intermediate)

What architectural distinction separates `GNU Radio` flowgraph processing from `Wireshark` packet dissection?

- **A**: GNU Radio processes continuous physical-layer I/Q waveforms (`PHY`: filtering, demodulation, symbol slicing), whereas Wireshark decodes structured Layer-2+ framed packets (`MAC/IP/HTTP`) already demodulated into `.pcap` bytes.
- **B**: Wireshark demodulates raw antennas directly via USB Audio.
- **C**: GNU Radio edits HTML stylesheets.
- **D**: Both only display CSV spreadsheets.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    SDR tools (`GNU Radio`, `SDR++`, `osint-fft`) bridge RF -> frames; packet tools (`Wireshark`, `Kismet`, `osint-wifi`) inspect decoded MAC/network headers.

    - **Why B is incorrect**: Wireshark requires an already-captured frame stream / driver capture.
    - **Why C is incorrect**: Unrelated.
    - **Why D is incorrect**: Both inspect deep telemetry/signals.

## 37. `M11-Q037` (GOSI-OBJ-05 | intermediate)

Why should students verify unlicensed ISM frequency rules (`e.g., 433.92 MHz in ITU Region 1 vs 915 MHz in Region 2`) before configuring regional passive SDR scan bands?

- **A**: Legally permitted unlicensed telemetry devices (weather sensors, garage meters, LoRa) occupy region-specific allocations; tuning the wrong region's frequency finds different licensed services instead.
- **B**: ITU regions change the speed of light.
- **C**: 433 MHz cannot reflect off aluminum.
- **D**: Wi-Fi moves to 10 MHz in Europe.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Knowing ITU Region 1/2/3 spectrum allocations prevents hunting European 433/868 LoRa IoT plans inside US 902–928 MHz bands or misreading regional allocations.

    - **Why B is incorrect**: `c` is constant in vacuum/air.
    - **Why C is incorrect**: Physics works globally.
    - **Why D is incorrect**: Wi-Fi uses globally harmonized 2.4/5/6 GHz channels (with minor upper-channel edge differences).

## 38. `M11-Q038` (GOSI-OBJ-05 | intermediate)

Suppose `LAB-11-02` displays an FFT peak with `noise_floor_dbfs = -54.7 dBFS` and carrier peak `+2.27 dBFS`. What is the carrier Signal-to-Noise Ratio (`SNR`) inside that narrow FFT bin?

- **A**: `+56.97 dB` (`+2.27 - (-54.7)`).
- **B**: `-52.43 dB`.
- **C**: `0 dB`.
- **D**: `433.92 dB`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Subtracting the negative dBFS noise median cleanly computes `2.27 - (-54.70) = 56.97 dB` bin SNR!

    - **Why B is incorrect**: Adds instead of taking difference (`P_sig - P_noise`).
    - **Why C is incorrect**: Signal clearly towers above noise.
    - **Why D is incorrect**: Confuses MHz carrier with decibel SNR.

## 39. `M11-Q039` (GOSI-OBJ-02 | intermediate)

Why should analysts refrain from publishing raw PCAP captures from public spaces or unmanaged guest networks openly without stripping or hashing client MAC addresses?

- **A**: Static legacy devices (medical implants, embedded sensors, unpatched hardware) still emit persistent vendor OUIs + preferred network lists enabling unwanted physical tracking/re-identification.
- **B**: PCAP files contain executable malware automatically.
- **C**: Publishing PCAP violates `zlib` patents.
- **D**: 802.11 frames encrypt vendor OUIs automatically.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Data minimization and privacy ethics apply even when frames are broadcast unencrypted over open radio spectrum.

    - **Why B is incorrect**: Libpcap stores raw packet byte records rather than self-executing code.
    - **Why C is incorrect**: Open standard.
    - **Why D is incorrect**: MAC source/destination addresses remain plaintext in 802.11 headers.

## 40. `M11-Q040` (GOSI-OBJ-06 | beginner)

When grading a standalone RF energy spike seen only once on an uncalibrated indoor SDR scan with unknown antenna gain, what Admiralty Credibility score fits best before multi-sensor/physical corroboration?

- **A**: 1 (`Confirmed by other sources`).
- **B**: 5 or 6 (`Improbable` / `Truth Cannot Be Judged`) paired with clear local interference/multipath caveats.
- **C**: Always A1.
- **D**: Zero confidence grading needed for radio waves.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Single uncalibrated RF spikes routinely come from switching power supplies, USB-3 hub EMI harmonics, or intermodulation—never assert source identity without physical/corroborative checks.

    - **Why A is incorrect**: Single uncalibrated sensor lack corroboration.
    - **Why C is incorrect**: Premature maximum confidence.
    - **Why D is incorrect**: Technical OSINT requires identical Admiralty/confidence discipline.

