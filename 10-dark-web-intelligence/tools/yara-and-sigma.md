# Tool Guide: `YARA` & `Sigma` (Defensive Detection Signatures)

- **Official Documentation**: [YARA Docs](https://yara.readthedocs.io/) (BSD-3-Clause) & [Sigma Specification](https://sigmahq.io/) (DRL 1.1) | **Verified**: `2026-12-17`
- **Interaction Tier**: `Local processing` (rule authoring & validation on benign test files/logs).

## Defensive Role in Dark Web CTI
- **YARA**: Matches benign test byte/string patterns in static threat teardowns cleanly (`no live malware execution required`).
- **Sigma**: Converts YAML SIEM logic cleanly into Splunk/Elastic detection queries targeting ATT&CK behaviors (`T1059`, `T1486`, `10-20`).
