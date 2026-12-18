# CTI-02: Threat Actor Classification & Campaign Attribution Limits

**Specialization**: `CTI` | **Competency Alignment**: Internal Levels 1–5

![CTI Architecture](../assets/cti-architecture.svg)

## Diamond Model & Kill Chain Integration
Cluster intrusive events across Victim, Capability, Infrastructure, and Adversary vertices.

## Why Shared Infrastructure != Attribution
Bulletproof ASNs, leased VPS instances, and reused packer stubs are frequently shared by independent brokers and crimeware customers. Separate *Observed Infrastructure*, *Reported Vendor Naming*, *Inferred Cluster*, and *Confirmed Attribution* explicitly inside STIX confidence scores.

## Legal, Ethical & Evidence Validation Guardrails
- Never conflate indirect correlations or unverified indicators with confirmed proof.
- Preserve original evidence artifacts with SHA-256 checksums and cite `[EV-*]` explicitly.

## Authoritative References (Verified 2026-12-18)
- MITRE ATT&CK & MITRE D3FEND — https://attack.mitre.org/ & https://d3fend.mitre.org/
- OASIS STIX 2.1 & TAXII 2.1 Standards — https://docs.oasis-open.org/cti/stix/v2.1/
- MISP & OpenCTI Official Docs — https://www.misp-project.org/ & https://docs.opencti.io/
- CISA KEV Catalog & FIRST EPSS — https://www.cisa.gov/known-exploited-vulnerabilities-catalog & https://www.first.org/epss/
- Sigma Detection Format & Caltagirone et al. Diamond Model — https://sigmahq.io/
