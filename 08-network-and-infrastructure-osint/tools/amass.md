# Tool Guide: `OWASP Amass`

- **Official Documentation**: [OWASP Amass GitHub & Wiki](https://github.com/owasp-amass/amass) | **License**: Apache-2.0 | **Verified**: `2026-12-17`
- **Interaction Tier**: `Passive collection` (`-passive`) OR `Authorized asset assessment` (active resolution/ASN mapping inside written scope).

## Architecture & Important Parameters
Written in Go, Amass correlates domain infrastructure graphs across public archives, ASN prefixes, WHOIS, and optional DNS resolvers into an internal asset database.
- `amass enum -passive -d example.org`: Aggregates CT logs and passive APIs *only* (no brute-force probes).
- `amass intel -asn 64520`: Inspects RIR/ASN boundaries defensively when scoping an organization's ASNs.

## Limitations & Safety Boundaries
- Active enumeration (`-active`, `-brute`) floods nameservers and conducts TLS/zone queries—use **exclusively** on explicitly authorized organizational scope (`08-12`, `08-16`).
- Free unauthenticated sources throttle rapidly; check current Amass v4 configuration schema if configuring API keys cleanly via env files (`04-05`).
