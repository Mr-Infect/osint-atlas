# Tool Guide: `Subfinder` (ProjectDiscovery)

- **Official Documentation**: [ProjectDiscovery Subfinder](https://github.com/projectdiscovery/subfinder) | **License**: MIT | **Verified**: `2026-12-17`
- **Interaction Tier**: `Passive collection` (queries external CT/pDNS/archive APIs; never resolves DNS directly unless piped downstream).

## Commands & Workflow Integration
```bash
# Passive collection (requires binary + optional provider-config.yaml; safe conceptual syntax):
subfinder -d org.example -silent -all
```
Designed to integrate cleanly in Unix pipelines (`subfinder -d ... | dnsx`)—keeping passive subdomain harvest cleanly decoupled from live DNS validation (`08-12`).

## Limitations & Safety
Passive discovery surfaces historical FQDNs that may now return `NXDOMAIN`; clearly separate *historically observed names* from *verified live subdomains* in reports unless scoped for downstream validation (`dnsx`). Never leak confidential investigation domains into public unauthenticated SaaS APIs without threat-model review (`08-01`).
