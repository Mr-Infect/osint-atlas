# Tool Guide: NumPy (Optional DSP Backend)

- **License**: `BSD-3-Clause` | **Official Documentation**: https://numpy.org/doc/
- **Last Verified**: `2026-12-17`
- **OS & Low-Resource Notes**: Runs safely offline (`Local processing`) on `4–8 GB RAM` Linux/macOS/Windows/WSL2 systems using prerecorded SigMF or PCAP files; USB monitor/SDR passthrough on WSL2 requires `usbipd-win` and is strictly optional.

## Purpose & Architecture
Vectorized complex array math (`np.complex64`, `np.fft.fft`) scaling SigMF captures cleanly (`osint-fft` defaults to stdlib so NumPy stays optional!).

## Installation & Safe Invocation
- **Installation**: Installed optionally inside `.venv` when processing multi-GB RF files.
- **Verified Command**: `np.fromfile('cap.sigmf-data', dtype=np.complex64)` (`Local processing`).

## Limitations & Ethical Boundaries
Never transmit unauthorized RF waves (`RX-only` rules), never inject deauthentication floods, and treat randomized `U/L=1` MACs and uncalibrated RSSI values as strictly non-identifying metadata.
