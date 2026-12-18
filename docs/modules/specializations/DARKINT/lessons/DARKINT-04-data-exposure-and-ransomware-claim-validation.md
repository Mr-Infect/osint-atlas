# DARKINT-04: Validating Ransomware & Data Exposure Claims (5-State Taxonomy)

**Specialization**: `DARKINT` | **Competency Alignment**: Internal Levels 1–5

![DARKINT Architecture](../assets/darkint-architecture.svg)

## Five Analytical States
Implement deterministic classification separating: (1) unverified rumors, (2) corroborated public reports, (3) confirmed organizational disclosures, (4) recycled historical dumps (`archive_first_seen_utc`), and (5) fabricated contradictory samples—without inspecting real stolen PII.

## Legal, Ethical & Evidence Validation Guardrails
- Never conflate indirect correlations or unverified indicators with confirmed proof.
- Preserve original evidence artifacts with SHA-256 checksums and cite `[EV-*]` explicitly.

## Authoritative References (Verified 2026-12-18)
- Tor Project v3 Onion Service Protocol Spec — https://spec.torproject.org/rend-spec-v3.html
- I2P Network Architecture Documentation — https://geti2p.net/en/docs/how/intro
- Europol IOCTA & ENISA Threat Landscape Public Reports — https://www.enisa.europa.eu/
- FATF Public Guidance on Virtual Assets & Risk — https://www.fatf-gafi.org/
