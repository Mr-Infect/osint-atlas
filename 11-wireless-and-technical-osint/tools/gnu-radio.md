# Tool Guide: GNU Radio

- **License**: `GPLv3` | **Official Documentation**: https://wiki.gnuradio.org/
- **Last Verified**: `2026-12-17`
- **OS & Low-Resource Notes**: Runs safely offline (`Local processing`) on `4–8 GB RAM` Linux/macOS/Windows/WSL2 systems using prerecorded SigMF or PCAP files; USB monitor/SDR passthrough on WSL2 requires `usbipd-win` and is strictly optional.

## Purpose & Architecture
Flowgraph DSP framework (`gnuradio-companion`) for offline SigMF replay and live SDR demodulation.

## Installation & Safe Invocation
- **Installation**: `sudo apt install gnuradio` / Conda radioconda (optional hardware/GUI tool).
- **Verified Command**: `SigMF Source -> QT GUI Frequency/Waterfall Sink` (`Local processing`)

## Limitations & Ethical Boundaries
Never transmit unauthorized RF waves (`RX-only` rules), never inject deauthentication floods, and treat randomized `U/L=1` MACs and uncalibrated RSSI values as strictly non-identifying metadata.
