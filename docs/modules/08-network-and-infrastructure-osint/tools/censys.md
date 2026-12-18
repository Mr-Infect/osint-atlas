# Tool Guide: `Censys` Search

- **Official Documentation**: [Censys Search & API Docs](https://search.censys.io/api) | **License**: Commercial SaaS (Free community tier with monthly query cap) | **Verified**: `2026-12-17`
- **Interaction Tier**: `Passive collection` (queries Censys historical host & certificate corpus).

## Capabilities & Use Cases
Censys specializes in full-internet **X.509 certificate** and multi-port service handshakes indexed alongside CT logs:
- Pivot across `parsed.names` (`SAN`s), `parsed.fingerprint_sha256`, and `autonomous_system.asn` without directly contacting target webservers.

## Limitations & Safety
Like Shodan, Censys reflects periodic scan snapshots subject to elastic cloud IP reuse; free accounts cap monthly query quotas. Use saved offline JSON fixtures (`LAB-08-06`, `LAB-08-08`) when learning certificate-to-host correlation without API keys.
