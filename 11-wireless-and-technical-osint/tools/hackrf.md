# Tool Guide: HackRF One (`hackrf_info`)

- **License**: `GPLv2 / OSHW` | **Official Documentation**: https://hackrf.readthedocs.io/
- **Last Verified**: `2026-12-17`
- **OS & Low-Resource Notes**: Runs safely offline (`Local processing`) on `4–8 GB RAM` Linux/macOS/Windows/WSL2 systems using prerecorded SigMF or PCAP files; USB monitor/SDR passthrough on WSL2 requires `usbipd-win` and is strictly optional.

## Purpose & Architecture
Half-duplex `1 MHz–6 GHz` research SDR (`20 MS/s`, 8-bit ADC). Keep TX amp off (`hackrf_transfer -r` RX-only!).

## Installation & Safe Invocation
- **Installation**: `sudo apt install hackrf`.
- **Verified Command**: `hackrf_info` (`Local processing` RX check; never transmit without license + Faraday cage).

## Limitations & Ethical Boundaries
Never transmit unauthorized RF waves (`RX-only` rules), never inject deauthentication floods, and treat randomized `U/L=1` MACs and uncalibrated RSSI values as strictly non-identifying metadata.
