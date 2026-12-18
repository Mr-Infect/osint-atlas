# Tool Guide: SigMF & OSINT-ATLAS `osint-iq` / `osint-fft`

- **License**: `CC BY-SA 4.0 / MIT` | **Official Documentation**: https://sigmf.org/
- **Last Verified**: `2026-12-17`
- **OS & Low-Resource Notes**: Runs safely offline (`Local processing`) on `4–8 GB RAM` Linux/macOS/Windows/WSL2 systems using prerecorded SigMF or PCAP files; USB monitor/SDR passthrough on WSL2 requires `usbipd-win` and is strictly optional.

## Purpose & Architecture
Vendor-neutral `.sigmf-data` + JSON `.sigmf-meta` format guaranteeing SHA-512 bit reproducibility across SDR tools.

## Installation & Safe Invocation
- **Installation**: Built directly into `.venv` (`osint-iq`, `osint-fft`).
- **Verified Command**: `.venv/bin/osint-iq file.sigmf-meta` & `.venv/bin/osint-fft file.sigmf-meta --svg out.svg`.

## Limitations & Ethical Boundaries
Never transmit unauthorized RF waves (`RX-only` rules), never inject deauthentication floods, and treat randomized `U/L=1` MACs and uncalibrated RSSI values as strictly non-identifying metadata.
