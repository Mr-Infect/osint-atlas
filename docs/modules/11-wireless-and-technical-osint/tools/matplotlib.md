# Tool Guide: Matplotlib (Optional Plotting)

- **License**: `PSF-based` | **Official Documentation**: https://matplotlib.org/
- **Last Verified**: `2026-12-17`
- **OS & Low-Resource Notes**: Runs safely offline (`Local processing`) on `4–8 GB RAM` Linux/macOS/Windows/WSL2 systems using prerecorded SigMF or PCAP files; USB monitor/SDR passthrough on WSL2 requires `usbipd-win` and is strictly optional.

## Purpose & Architecture
Publication-grade PSD and constellation plots (supplementing `osint-fft`'s zero-dependency SVG output).

## Installation & Safe Invocation
- **Installation**: Optional visualization library.
- **Verified Command**: `plt.specgram(iq, Fs=fs)` (`Local processing`).

## Limitations & Ethical Boundaries
Never transmit unauthorized RF waves (`RX-only` rules), never inject deauthentication floods, and treat randomized `U/L=1` MACs and uncalibrated RSSI values as strictly non-identifying metadata.
