# FININT-04: Public Sanctions Screening & False-Positive Clearance

**Specialization**: `FININT` | **Competency Alignment**: Internal Levels 1–5

![FININT Architecture](../assets/finint-architecture.svg)

Builds deterministic watchlist triage requiring jurisdiction, DOB/registration ID, and address confirmation.

## Legal, Ethical & Evidence Validation Guardrails
- Never conflate indirect correlations or unverified indicators with confirmed proof.
- Preserve original evidence artifacts with SHA-256 checksums and cite `[EV-*]` explicitly.

## Authoritative References (Verified 2026-12-18)
- SEC EDGAR Public API Docs — https://www.sec.gov/edgar/searchedgar/accessing-edgar-data
- UK Companies House API & GLEIF LEI — https://www.gleif.org/
- OFAC & UN Security Council Public Sanctions Lists — https://ofac.treasury.gov/
