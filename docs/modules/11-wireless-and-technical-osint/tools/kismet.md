# Tool Guide: Kismet Wireless

- **License**: `GPLv2` | **Official Documentation**: https://www.kismetwireless.net/docs/
- **Last Verified**: `2026-12-17`
- **OS & Low-Resource Notes**: Runs safely offline (`Local processing`) on `4–8 GB RAM` Linux/macOS/Windows/WSL2 systems using prerecorded SigMF or PCAP files; USB monitor/SDR passthrough on WSL2 requires `usbipd-win` and is strictly optional.

## Purpose & Architecture
Passive wireless IDS, WIDS, 802.11/BLE/SDR logger detecting rogue AP SSID collisions and probe patterns.

## Installation & Safe Invocation
- **Installation**: `sudo apt install kismet` (Linux/macOS; WSL2 struggles with direct Wi-Fi monitor mode—use `.pcapng` offline import).
- **Verified Command**: `kismet --no-ncurses -c offline.pcap` (`Local processing`).

## Limitations & Ethical Boundaries
Never transmit unauthorized RF waves (`RX-only` rules), never inject deauthentication floods, and treat randomized `U/L=1` MACs and uncalibrated RSSI values as strictly non-identifying metadata.
