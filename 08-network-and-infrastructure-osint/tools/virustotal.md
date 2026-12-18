# Tool Guide: `VirusTotal` (Infrastructure Relations)

- **Official Documentation**: [VirusTotal API v3 Docs](https://docs.virustotal.com/reference/overview) | **License**: Commercial SaaS (Free community UI & restricted 500 req/day non-commercial API) | **Verified**: `2026-12-17`
- **Interaction Tier**: `Passive collection` (`domain` / `ip_address` passive DNS & graph lookups; NEVER upload confidential client documents!).

## Infrastructure Pivoting & Cautions
VirusTotal aggregates passive DNS resolutions (`resolutions`), historical WHOIS/TLS certificates, and community malware associations.
- **Avoid Circular IOC Traps (`08-17`)**: One false-positive AV engine detection on an unrelated file hosted months ago on a shared CDN edge IP (`203.0.113.50`) causes `communicating_files` / `downloaded_files` views to look alarming unless filtered strictly by timestamp and hosting architecture (`LAB-08-08`).
- **OPSEC**: Public file uploads distribute binaries globally to commercial intelligence subscribers.
