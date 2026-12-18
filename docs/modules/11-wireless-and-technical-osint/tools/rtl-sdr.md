# Tool Guide: RTL-SDR (`rtl_sdr` / `rtl_433`)

- **License**: `GPLv2+` | **Official Documentation**: https://osmocom.org/projects/rtl-sdr/wiki
- **Last Verified**: `2026-12-17`
- **OS & Low-Resource Notes**: Runs safely offline (`Local processing`) on `4–8 GB RAM` Linux/macOS/Windows/WSL2 systems using prerecorded SigMF or PCAP files; USB monitor/SDR passthrough on WSL2 requires `usbipd-win` and is strictly optional.

## Purpose & Architecture
Low-cost `~$30` receive-only USB dongle (`500 kHz–1.75 GHz`, 8-bit ADC) incapable of RF transmission.

## Installation & Safe Invocation
- **Installation**: `sudo apt install rtl-sdr`; Windows uses WinUSB via Zadig; WSL2 needs `usbipd-win`.
- **Verified Command**: `rtl_test` (`Local processing`), `rtl_433 -r offline.cu8` (offline decode).

## Limitations & Ethical Boundaries
Never transmit unauthorized RF waves (`RX-only` rules), never inject deauthentication floods, and treat randomized `U/L=1` MACs and uncalibrated RSSI values as strictly non-identifying metadata.
