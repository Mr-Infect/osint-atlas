# CYBER-INT Tool Selection Framework

See centralized catalog at [../TOOL_CATALOG.md](../TOOL_CATALOG.md).

| Ecosystem Tool | Purpose | License / Tier | Offline Alternative Inside `.venv` |
|---|---|---|---|
| Amass / Subfinder / DNSx / HTTPx | Authorized Passive/Safe Asset Discovery | Apache 2.0 / MIT | `dns_analyzer.py` + `rdap_processor.py` |
| crt.sh / RIPEstat / Shodan / Censys | CT Logs, BGP & Internet Telemetry | Open / Freemium | `ct_analyzer.py` + `asn_prefix_analyzer.py` |
| CISA KEV & FIRST EPSS | Exploited CVE & 30-day Probability | Public / Open | `workspaces.cyber_prioritize_vulnerability` |
| Wazuh / Elastic / Zeek / Suricata | Defensive SIEM & Network Telemetry | GPL / Elastic / BSD | Local enriched JSON fixture correlation |
