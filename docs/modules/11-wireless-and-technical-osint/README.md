# Module 11: Wireless and Technical OSINT

Module 11 introduces radio-frequency (RF) physics, Software-Defined Radio (SDR) digital signal processing, public civic telemetry signals, IEEE 802.11 Wi-Fi and Bluetooth Low Energy (BLE) management metadata, MAC randomization defenses, public wireless geolocation limitations, and ethical receive-only technical audits.

## Strict Hardware-Optional & Receive-Only Architecture
- **100% Hardware-Optional**: Every mandatory lab executes cleanly on standard 4–8 GB RAM Linux, macOS, and Windows/WSL2 laptops using deterministic pure-Python SigMF IQ archives (`osint-iq`, `osint-fft`) and synthetic libpcap captures (`osint-wifi`).
- **Strict Lawful Passive Scope**: Module 11 covers **passive observation of unencrypted public civic broadcasts and owned lab fixtures only**. It never teaches RF transmission without licensing, jamming, fake cellular IMSI simulation, or decrypting private communications.

## Module Contents
- **12 Technical Chapters**: `lessons/11-01` through `11-12`
- **9 Diagrams**: `assets/` (including live pure-Python FFT plot output `synth_fft_preview.svg`)
- **13 Tool Guides**: `tools/` (GNU Radio, SDR++, Gqrx, CubicSDR, RTL-SDR, HackRF, Wireshark, Kismet, NumPy, SciPy, Matplotlib, SigMF, Scapy)
- **5 Hardware-Free Labs**: `labs/lab-11-01` through `lab-11-05`
- **4 CLI Utilities**: `osint-rf-gen`, `osint-iq`, `osint-fft`, `osint-wifi`
- **40 Original Assessment Items**: `assessments/module-11-questions.json`
