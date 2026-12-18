# CTI-04: Threat Infrastructure & STIX 2.1 Graph Correlation

**Specialization**: `CTI` | **Competency Alignment**: Internal Levels 1–5

![CTI Architecture](../assets/cti-architecture.svg)

## Pivot Discipline
Correlate passive DNS history, X.509 certificate chains, ASN announcements, and MalwareBazaar/ThreatFox/URLhaus metadata while checking base-rate multi-tenancy traps before asserting dedicated C2 control.

## STIX 2.1 Bundles
Bind `indicator`, `malware`, `threat-actor`, `infrastructure`, and `relationship` objects cleanly to immutable `EV-*` source records.

## Legal, Ethical & Evidence Validation Guardrails
- Never conflate indirect correlations or unverified indicators with confirmed proof.
- Preserve original evidence artifacts with SHA-256 checksums and cite `[EV-*]` explicitly.

## Authoritative References (Verified 2026-12-18)
- MITRE ATT&CK & MITRE D3FEND — https://attack.mitre.org/ & https://d3fend.mitre.org/
- OASIS STIX 2.1 & TAXII 2.1 Standards — https://docs.oasis-open.org/cti/stix/v2.1/
- MISP & OpenCTI Official Docs — https://www.misp-project.org/ & https://docs.opencti.io/
- CISA KEV Catalog & FIRST EPSS — https://www.cisa.gov/known-exploited-vulnerabilities-catalog & https://www.first.org/epss/
- Sigma Detection Format & Caltagirone et al. Diamond Model — https://sigmahq.io/
