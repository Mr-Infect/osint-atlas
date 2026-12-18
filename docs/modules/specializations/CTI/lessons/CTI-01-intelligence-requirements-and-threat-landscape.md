# CTI-01: Intelligence Requirements & Threat Landscape Assessment

**Specialization**: `CTI` | **Competency Alignment**: Internal Levels 1–5

![CTI Architecture](../assets/cti-architecture.svg)

## Threat Intelligence Beyond Raw Feeds
Ingesting uncurated public blocklists creates alert fatigue rather than intelligence. CTI begins with Priority Intelligence Requirements (PIRs) tying threat actor capabilities and victim sector exposure directly to defensive architecture decisions.

## Indicator Lifecycle & Decay
Transient infrastructure (documentation prefixes `198.51.100.42`, shared CDN nodes) rapidly ages out. Track creation, first-seen, last-seen, sighting frequency, and explicit TTL expiration before pushing IOCs into SIEM watchlists.

## Legal, Ethical & Evidence Validation Guardrails
- Never conflate indirect correlations or unverified indicators with confirmed proof.
- Preserve original evidence artifacts with SHA-256 checksums and cite `[EV-*]` explicitly.

## Authoritative References (Verified 2026-12-18)
- MITRE ATT&CK & MITRE D3FEND — https://attack.mitre.org/ & https://d3fend.mitre.org/
- OASIS STIX 2.1 & TAXII 2.1 Standards — https://docs.oasis-open.org/cti/stix/v2.1/
- MISP & OpenCTI Official Docs — https://www.misp-project.org/ & https://docs.opencti.io/
- CISA KEV Catalog & FIRST EPSS — https://www.cisa.gov/known-exploited-vulnerabilities-catalog & https://www.first.org/epss/
- Sigma Detection Format & Caltagirone et al. Diamond Model — https://sigmahq.io/
