# Lesson 09-01: Corporate Intelligence Fundamentals

**Lesson ID:** `09-01` | **Estimated Study Duration:** 75 minutes | **Prerequisites:** `01-01`, `03-06`, `05-07` | **GOSI Alignment:** `GOSI-OBJ-06`

## Learning Objectives
1. Define Corporate and Business OSINT scope across supplier due diligence, M&A screening, fraud triage, sanctions compliance, and brand protection.
2. Separate legally verifiable registry facts from financial stress signals and circumstantial affiliation clues.
3. Enforce strict open-record boundaries and non-equivalency rules (`risk indicator != wrongdoing proof`).

---

## 1. Strategic Context of Corporate OSINT
Organizations rarely operate in isolation; they procure cloud vendors, extend credit to counterparties, enter joint ventures, and defend brands online. **Corporate Intelligence** aggregates statutory filings, financial reports, court dockets, intellectual property registries, procurement awards, and external digital infrastructure (`08-18`) into reproducible counterparty assessments (`GOSI-OBJ-06`).

Unlike consumer attribution (heavily bounded by privacy minimization), corporate entities file mandatory public disclosures under commercial statute (`SEC`, `UK Companies House`, `GLEIF`). Yet public records contain subtle traps: outdated director names, virtual registered-agent addresses shared by hundreds of legitimate firms, and shell holding tiers.

## 2. Investigative Applications & Ethical Guardrails
- **Third-Party Vendor & Supply-Chain Due Diligence**: Confirming a prospective contractor is legally active, solvent, and free of undisclosed sanctions links before signing contracts.
- **Mergers & Acquisitions (`M&A`) / Competitive Intelligence**: Auditing public patent portfolios, hiring patterns, subsidiary growth, and revenue dependencies legally without illicit pretexting or trade-secret theft.
- **Brand Protection & Impersonation Defense**: Detecting unauthorized corporate clones, fake procurement invoicing portals, and deceptive domain registrations (`09-11`).

> **Core Analytic Rule:** An isolated indicator—such as a recent change of officers, an offshore holding company, or a low cash reserve—is an **analytical prompt to ask deeper questions**, NEVER standalone evidence of fraud or criminal conduct.

## 3. Safe Local Demonstration (`Local processing`)

```bash
# Local processing: inspect normalized synthetic corporate entities offline
.venv/bin/osint-corp-norm 09-business-and-corporate-intelligence/datasets/synthetic_corporates.json
```

## 4. Common Mistakes & Limitations
- **Legal vs. Beneficial Confusion**: Assuming the registered agent listed on Delaware/UK filings owns the enterprise.
- **Freshness Lag**: Annual accounts often trail operational reality by 9–18 months after fiscal year-end.

## 5. Key Takeaways & References
- Combine multi-registry corroboration with chronological continuity; avoid treating registered-agent hubs or name matches as guilt.
- FATF Recommendation 24 ([https://www.fatf-gafi.org/](https://www.fatf-gafi.org/)) | `SOURCES.md`.
- **Next Lesson:** [09-02: Corporate Structures and Legal Entities](09-02-corporate-structures-and-legal-entities.md)
