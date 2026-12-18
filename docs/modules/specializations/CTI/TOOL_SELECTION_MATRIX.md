# CTI Tool Selection Framework

See centralized catalog at [../TOOL_CATALOG.md](../TOOL_CATALOG.md).

| Ecosystem Tool | Purpose | License / Tier | Offline Alternative Inside `.venv` |
|---|---|---|---|
| MISP / OpenCTI | Threat Sharing & Graph TIP | AGPL-3.0 / Apache 2.0 | `osint_atlas.dw_stix_engine` + `intel_db` |
| ATT&CK Navigator / Sigma | TTP Matrix & Portable Detections | Apache 2.0 / DRL | `workspaces.cti_match_sigma_and_score` |
| CISA KEV & FIRST EPSS | Exploited CVE & 30-day Probability Feeds | Public / Open | `workspaces.cyber_prioritize_vulnerability` |
| YARA / Suricata / Wazuh | Payload & Network/SIEM Signatures | BSD / GPL / GPL | Local log/benign YARA string test harnesses |
