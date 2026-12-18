# Module 05 — Digital Identity Investigations

**Module ID:** `M05` | **License:** CC BY-SA 4.0 (`LICENSE-CONTENT`) | **Estimated Study Time:** 20–26 hours

Digital identity investigation is fundamentally an **evidence-validation and entity-resolution discipline**, not a game of running username scripts until an internet handle turns green. In real investigations, shared handles, common names, recycled telephone numbers, domain WHOIS/RDAP privacy proxies, and automated scrapers produce high volumes of **identity collisions**—separate individuals or automated accounts erroneously merged into a single profile.

Module 05 teaches how to decompose digital footprints into typed **identity selectors**, model direct versus indirect attribution evidence, normalize and match messy records using deterministic and probabilistic **record linkage** (`Levenshtein`, `Jaro-Winkler`, token Jaccard, phonetic/prefix blocking, Fellegi-Sunter-style weighted scoring), measure matcher quality against synthetic ground truth (**precision, recall, F1, confusion matrices**), assess organizational impersonation and fraud indicators, perform **authorized credential/breach exposure triage** (including *k*-anonymity verification concepts), and enforce **data minimization** so investigations do not become privacy violations.

> **Ethical & Legal Boundary:** Every lesson, dataset, tool workflow, and laboratory in Module 05 uses fictional personas, synthetic non-dialable telephone numbers (`+1-555-01xx`, `+44-7700-900xxx`), RFC 2606 example domains (`*.example`, `example.org`, `example.com`), consenting/organizational scope assumptions, and mocked API fixtures. OSINT-ATLAS strictly prohibits workflows for stalking, doxxing private individuals, bypassing privacy controls, accessing private accounts, or harvesting real leaked credentials (`ETHICS.md`).

## Module Structure

| Component | Contents | Target Links |
|---|---|---|
| Core Guides | Objectives, prerequisites, study guide, GOSI alignment, glossary, review | [LEARNING_OBJECTIVES.md](LEARNING_OBJECTIVES.md), [STUDY_GUIDE.md](STUDY_GUIDE.md), [EXAM_ALIGNMENT.md](EXAM_ALIGNMENT.md), [GLOSSARY.md](GLOSSARY.md), [MODULE_REVIEW.md](MODULE_REVIEW.md) |
| Lessons (13) | Footprints, selectors, usernames, emails, phones, ER math, collisions, fraud, breach triage, confidence, privacy | [lessons/](lessons/05-01-digital-identity-and-digital-footprints.md) |
| Tool Guides (10) | Maltego CE, SpiderFoot, HIBP, Sherlock, RapidFuzz, phonenumbers, Python email, NetworkX, SQLite linkage, Gephi | [tools/](tools/rapidfuzz.md) |
| Reference Sheet & Diagram | Record-linkage cheat sheet & ER architecture SVG | [identity-resolution-cheatsheet.md](cheat-sheets/identity-resolution-cheatsheet.md), [entity-resolution-architecture.svg](assets/entity-resolution-architecture.svg) |
| Synthetic Datasets | Deterministic generator (`osint-id-gen`) + Small 100-row sample | [datasets/](datasets/README.md) |
| Laboratories (4) | Collisions, entity resolution engineering, impersonation assessment, authorized breach triage | [LAB-05-01](labs/lab-05-01-identity-collision-investigation/README.md) .. [LAB-05-04](labs/lab-05-04-authorized-exposure-assessment/README.md) |
| Case Studies (2) | False attribution collision & organizational impersonation assessment | [cs-05-01](case-studies/cs-05-01-identity-collision-false-attribution.md), [cs-05-02](case-studies/cs-05-02-organizational-impersonation-assessment.md) |
| Assessment | 50 original multiple-choice & metric-interpretation items | [module-05-questions.json](assessments/module-05-questions.json) |
