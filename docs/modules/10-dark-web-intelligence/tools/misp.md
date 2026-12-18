# Tool Guide: `MISP` (Malware Information Sharing Platform)

- **Official Documentation**: [MISP Documentation](https://www.misp-project.org/documentation/) | **License**: GPLv3 / AGPL | **Verified**: `2026-12-17`
- **Interaction Tier**: `Local processing` (self-hosted instance) / `Authorized feed sync`.

## Key Concepts & False-Positive Protection
- **Events & Attributes**: Structured incident containers storing typed observables (`ip-dst`, `domain`, `sha256`, `btc`).
- **Warninglists**: Mandatory built-in allowlists filtering benign internet hubs (`8.8.8.8`, CDNs, RFC 5737 ranges) before pushing indicators to firewalls (`10-23`).
- **Galaxies & Taxonomies**: Built-in `MITRE ATT&CK` and `Admiralty Scale` (`admiralty-scale:source-reliability="b"`) tagging.

## Low-RAM Alternative
Run `.venv/bin/osint-dw-stix` (SQLite + JSON mode) cleanly in `< 20 MB RAM` without spinning up PHP/MySQL/Redis MISP containers (`LAB-10-12`).
