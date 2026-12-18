# Module 09 — Corporate and Business Intelligence

**Module ID:** `M09` | **License:** CC BY-SA 4.0 (`LICENSE-CONTENT`) | **Estimated Study Time:** 20–26 hours

Corporate and Business Intelligence examines legally accessible public company registries, Legal Entity Identifiers (`LEIs`), beneficial ownership filings, standardized financial statements, public procurement contracts, intellectual property records, regulatory/sanctions disclosures, and digital domain footprints to assess organizational legitimacy, counterparty risk, and supply-chain resilience (`GOSI-OBJ-06`).

Unlike consumer attribution, corporate intelligence requires separating **distinct legal personhood** across parent/subsidiary trees, calculating **direct and indirect ultimate beneficial ownership (`UBO`)**, distinguishing statistical name collisions on sanctions screening lists from confirmed matches, and auditing financial filings (`SEC EDGAR`, `UK Companies House`, `India MCA`) without mistaking single-year financial strain or shared registered-agent addresses for fraud.

> **Ethical & Legal Boundary:** All sources covered are official public-record portals and open registries (`SEC EDGAR`, `UK Companies House` under OGLv3, `GLEIF`, `OpenCorporates` under `ODbL`, `World Bank`, official sanctions portals). OSINT-ATLAS strictly prohibits bypassing paywalled registries, scraping private personal residential filings illegally, or equating isolated corporate risk flags with proof of criminal wrongdoing. Mandatory labs operate cleanly offline using synthetic multi-jurisdiction fixtures (`*.example`, `*.test`).

## Module Structure

| Component | Deliverables | Quick Links |
|---|---|---|
| Core Guides | Objectives, prerequisites, study guide, GOSI alignment, glossary, review | [LEARNING_OBJECTIVES.md](LEARNING_OBJECTIVES.md), [STUDY_GUIDE.md](STUDY_GUIDE.md), [EXAM_ALIGNMENT.md](EXAM_ALIGNMENT.md), [GLOSSARY.md](GLOSSARY.md), [MODULE_REVIEW.md](MODULE_REVIEW.md) |
| Lessons (12) | Corporate architecture (`09-01`–`09-04`), Financials & relationships (`09-05`–`09-07`), Risk, fraud & due diligence (`09-08`–`09-12`) | [09-01: Corporate Fundamentals](lessons/09-01-corporate-intelligence-fundamentals.md) |
| Tool Guides (11) | `OpenCorporates`, `SEC EDGAR API`, `GLEIF API`, `OpenRefine`, `Maltego CE`, `Gephi`, `NetworkX`, `Pandas`, `SQLite/DuckDB`, `Sanctions Lists`, `Financial Libraries` | [tools/sec-edgar-api.md](tools/sec-edgar-api.md) |
| Cheat Sheet & Sources | Multi-jurisdiction registry guide + financial formula reference | [Cheat Sheet](cheat-sheets/corporate-intelligence-cheatsheet.md), [SOURCES.md](references/SOURCES.md) |
| Laboratories (5) | Entity verification, UBO/subsidiary graphs, financial statements, supply-chain due diligence, corporate impersonation | [LAB-09-01](labs/lab-09-01-corporate-registration-and-entity-verification/README.md) .. [LAB-09-05](labs/lab-09-05-corporate-impersonation-and-digital-exposure/README.md) |
| Case Studies (2) | Shell-company registered-agent collision, procurement conflict & brand abuse assessment | [cs-09-01](case-studies/cs-09-01-registered-agent-name-collision.md) |
| Assessment | 40 original M09 questions (`LEI`, `UBO` math, ratios, `EDGAR`/`OGL`/`ODbL`, sanctions triage) | [module-09-questions.json](assessments/module-09-questions.json) |
