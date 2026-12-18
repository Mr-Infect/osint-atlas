# Tool Guide: Gqrx

- **License**: `GPLv3` | **Official Documentation**: https://gqrx.dk/
- **Last Verified**: `2026-12-17`
- **OS & Low-Resource Notes**: Runs safely offline (`Local processing`) on `4–8 GB RAM` Linux/macOS/Windows/WSL2 systems using prerecorded SigMF or PCAP files; USB monitor/SDR passthrough on WSL2 requires `usbipd-win` and is strictly optional.

## Purpose & Architecture
Qt-based SDR receiver frontend powered by GNU Radio / SoapySDR for narrowband FM/AM/SSB civic reception.

## Installation & Safe Invocation
- **Installation**: `sudo apt install gqrx-sdr` (Linux/macOS).
- **Verified Command**: Set `File` device string to replay local IQ captures passively (`Local processing`).

## Limitations & Ethical Boundaries
Never transmit unauthorized RF waves (`RX-only` rules), never inject deauthentication floods, and treat randomized `U/L=1` MACs and uncalibrated RSSI values as strictly non-identifying metadata.
