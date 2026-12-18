# Tool Guide: SciPy Signal Processing (Optional)

- **License**: `BSD-3-Clause` | **Official Documentation**: https://docs.scipy.org/doc/scipy/reference/signal.html
- **Last Verified**: `2026-12-17`
- **OS & Low-Resource Notes**: Runs safely offline (`Local processing`) on `4–8 GB RAM` Linux/macOS/Windows/WSL2 systems using prerecorded SigMF or PCAP files; USB monitor/SDR passthrough on WSL2 requires `usbipd-win` and is strictly optional.

## Purpose & Architecture
STFT spectrograms, FIR/IIR bandpass filters, and peak finders for multi-minute wideband IQ streams.

## Installation & Safe Invocation
- **Installation**: Optional scientific wheel.
- **Verified Command**: `scipy.signal.spectrogram(iq, fs=1.024e6)` (`Local processing`).

## Limitations & Ethical Boundaries
Never transmit unauthorized RF waves (`RX-only` rules), never inject deauthentication floods, and treat randomized `U/L=1` MACs and uncalibrated RSSI values as strictly non-identifying metadata.
