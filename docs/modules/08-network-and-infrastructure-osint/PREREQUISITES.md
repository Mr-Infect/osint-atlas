# Module 08 — Prerequisites

## Technical Prerequisites

- **Modules 00–04**: Command-line fluency (`bash`, `grep`, `jq`, `curl`), Python virtual environment (`.venv`), evidence hashing (`osint-hash`, `osint-manifest`), HTTP request/response lifecycle (`04-02`), and investigator OPSEC boundaries (`02-06` DNS/WebRTC exposure, `02-07` VPN/Tor).
- **Binary & Hexadecimal Basics**: Ability to convert 8-bit octets (`0–255`) and 16-bit hexadecimal hextets (`0000–ffff`) taught in Module 00 (`00-03`).

## Software & Hardware Requirements

- **OS & RAM**: Linux / macOS / Windows WSL2 with 4 GB+ RAM; all 8 laboratories run **100% offline** using Python 3.10+ stdlib and local system binaries (`openssl`, `dig`, `nslookup`, `host`, `curl` optional where pre-installed).
- **Installed Python Environment**: Existing repo `.venv` (`uv pip install --python .venv/bin/python --no-deps -e .`). Zero commercial API keys (`Shodan`, `Censys`, `VirusTotal`, `SecurityTrails`) are required—mocked API fixtures replicate exact production schemas locally.
