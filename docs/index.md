# OSINT-ATLAS Documentation Portal

**Advanced Training, Learning, and Analysis System for Open-Source Intelligence**

**Development Scope**: Finalized at **Phase 8** (Maintenance Mode — No Phase 9 or Phase 10 Planned).

OSINT-ATLAS is a free, independent, self-paced OSINT curriculum, reproducible Python toolkit, AI-assisted intelligence workbench, and ten-track professional specialization ecosystem designed to run cleanly on affordable `4–8 GB` RAM laptops without commercial subscriptions.

> **Independence Notice**: OSINT-ATLAS is an independent open-source educational project and is **not** affiliated with, sponsored by, or endorsed by SANS Institute or GIAC. Alignment references to GIAC GOSI and SANS SEC497 reflect public descriptions only and never guarantee exam scores.

## Curriculum & Specialization Highlights

- **Core OSINT & Reporting (`Modules 00–14`)**: `161` foundational through advanced operational lessons (`00` Orientation, `01` Fundamentals, `02` OPSEC, `03` Search, `04` Collection/ETL, `05` Digital Identity, `06` SOCMINT, `07` Multimedia/GEOINT, `08` Infrastructure, `09` Corporate, `10` Dark Web, `11` Wireless, `12` Structured Analysis, `13` Python Engineering & Workbench, `14` Professional Reporting).
- **Integrated Capstones ([`16-capstone-investigations`](modules/16-capstone-investigations/README.md))**: `CAP-P3-01` through `CAP-P7-01`.
- **Supplementary AI Engineering (`Modules 18–20`)**: Foundations (`SUPP-AI-A`), Hybrid RAG/GraphRAG/MCP/8-Agent Systems (`SUPP-AI-B`), OWASP LLM/MITRE ATLAS Security & `ATLAS-INTEL-BENCH` (`SUPP-AI-C`).
- **Ten Professional Specializations ([`specializations`](modules/specializations/README.md))**: `CTI`, `DARKINT`, `GEOINT`, `FININT`, `DFIR-OSINT`, `CYBER-INT`, `HR-INT`, `AI-INT`, `INFO-INT`, and `TECH-INT`, complete with `30` SOPs, `40` labs, `20` case studies, `10` portfolio projects, Underground Observatory, and [ATLAS Skill Passport](skill-passport.md).

## Quick Verification Workflow

```bash
.venv/bin/pytest
.venv/bin/osint-validate --repo-root .
.venv/bin/osint-exam --gosi-only --count 25
.venv/bin/osint-exam --list-stats
```
