# Dark Web Intelligence Cyber Range (Isolated Training Environment)

**Binding Policy:** `127.0.0.1` Localhost Only | **RAM Profile:** `< 40 MB` Lightweight Python Mode (or Docker Compose) | **Internet Required:** None (`100% Offline`)

Provides eight isolated synthetic intelligence services simulating research workflows without exposing real criminal markets, leaked credentials, or external telemetry:

1. **Service 1 (`/forum`) — Fictional Research Forum**: Synthetic aliases (`BrokerZero_99`, `ArchivistDoc`), sockpuppet vouches, contradictory claims, and PGP fingerprints.
2. **Service 2 (`/search?q=...`) — Fictional Search Index**: Simulated indexing limits, ranking bias, and historical version links.
3. **Service 3 (`/exposure`) — Simulated Exposure Portal**: Fictional org notices (`riverwatch.example`) with contradictory claims (`ZERO real passwords`).
4. **Service 4 (`/feed`) — Intelligence Feed**: Synthetic JSON & STIX 2.1 bundles with expiration dates & duplicate IOCs.
5. **Service 5 (`/advisory`) — Public Advisory Mirror**: Redistributable defensive advisory summaries (`CISA`-style synthetic notices + CVE/ATT&CK).
6. **Service 6 (`/archive`) — Historical Archive**: Cached snapshots showing modified claims and legacy 2021 dates.
7. **Service 7 (`/blockchain`) — Blockchain Simulator**: Synthetic UTXO + CoinJoin + `VASP` deposit flows (`tb1q...`).
8. **Service 8 (`/evidence`) — Evidence Service**: Signed benign `.txt`/`.asc` messages, tampered test artifacts, and SHA-256 manifests.

## Commands
```bash
# Lightweight default launch (127.0.0.1:8780, < 40 MB RAM)
.venv/bin/python 10-dark-web-intelligence/cyber-range/scripts/range_server.py --port 8780

# Automated health & all-8-service endpoint check (ephemeral port safe)
.venv/bin/python 10-dark-web-intelligence/cyber-range/scripts/verify_range.py

# Optional containerized Compose launch (binds 127.0.0.1 only, internal bridge)
docker compose -f 10-dark-web-intelligence/cyber-range/compose.yaml up -d
```
