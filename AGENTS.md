# AGENTS.md — Persistent Project Rules for OSINT-ATLAS

## Project Identity
OSINT-ATLAS is an independent, open-source, self-paced Open-Source Intelligence (OSINT) training, laboratory, tooling, and GIAC GOSI certification-preparation ecosystem.

- **Original Educational Content License**: CC BY-SA 4.0 (`LICENSE-CONTENT`)
- **Original Software License**: MIT (`LICENSE-CODE`)
- **Independence**: OSINT-ATLAS is NOT affiliated with, endorsed by, or an official product of SANS Institute or GIAC. SANS SEC497 and GIAC GOSI names are referenced descriptively for curriculum alignment only.

## Project Status & Maintenance Workflow
**Project Scope**: Finalized at **Phase 8** (Phases 1–8 complete; original Phases 9 and 10 cancelled). Maintenance contributions focus strictly on bug fixes, security patches, documentation accuracy, and test reliability rather than new modules or curriculum expansion.

At the beginning of a maintenance session:
1. Read `AGENTS.md`, `PROJECT_SUMMARY.md`, and `PROGRESS.md`.
2. Inspect `git status` and recent changes.
3. Verify affected tests, linters, and documentation builds cleanly before editing.
4. Keep changes minimal, accurate, and scoped strictly to maintenance.

## Non-Negotiable Quality & Safety Rules
1. **No Fabrication**: Never invent URLs, references, tool outputs, research papers, or certification objectives. Clearly distinguish tested outputs from illustrative sample outputs.
2. **Copyright & Exam Integrity**: Never reproduce proprietary SANS/GIAC books, slides, labs, or real/recalled exam questions. All content, labs, datasets, and assessments must be 100% original.
3. **Ethical Boundaries**: Never provide workflows for stalking, doxxing private individuals, accessing private accounts, exploiting third-party systems, or collecting real leaked credentials. Use fictional identities, synthetic datasets, reserved domains (`example.com`, `example.org`, `*.test`), and documentation IP ranges (`192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`, `2001:db8::/32`).
4. **Offline-First Reproducibility**: Every lab must run on affordable hardware (4–8 GB RAM supported) and include offline fixtures so external API/network limits never break verification.
5. **No Empty Placeholders**: Do not create empty Markdown files or meaningless placeholder directories. Every file created must contain usable material.
6. **Code Standards**: Python >= 3.10, full type annotations, docstrings, `argparse` CLI help, input validation, structured logging, MIT license header or attribution, zero hardcoded secrets, `ruff` + `mypy` + `pytest` passing.
7. **Evidence & Tool Honesty**: Label every documented command as `Read-only`, `Local processing`, `External network request`, or `Environment modification`. Explain tool limitations and when NOT to use a tool.
8. **Coverage Honesty**: Calculate `CURRICULUM_MAP.md` and `curriculum-map.json` coverage strictly from verified deliverables on disk. Never fabricate 90% or 100% alignment scores.
9. **Local Python Environment**: Always run tooling inside `.venv` (e.g., `.venv/bin/pytest`, `.venv/bin/ruff`, `.venv/bin/mypy`, `.venv/bin/mkdocs`). Never install system-wide packages.

## Repository Layout Rules
- Core and supplementary modules: `00-course-orientation/` through `14-professional-intelligence-reporting/`, `16-capstone-investigations/`, and `18-ai-and-llm-foundations/` through `20-ai-security-and-evaluation/`.
- Professional specializations: `specializations/` (`CTI`, `DARKINT`, `GEOINT`, `FININT`, `DFIR-OSINT`, `CYBER-INT`, `HR-INT`, `AI-INT`, `INFO-INT`, `TECH-INT`).
- Each module/specialization contains populated directories/files (`README.md`, `LEARNING_OBJECTIVES.md`, `PREREQUISITES.md`, `STUDY_GUIDE.md`, `GLOSSARY.md`, plus `lessons/`, `labs/`, `assessments/`, `assets/`, `references/`, `case-studies/`, `sops/`, `portfolio-project/`, etc. where applicable).
- Core Python package: `tools/osint_atlas/` with CLI entry points, tested via `tests/`.
- Documentation site: `mkdocs.yml` pointing to `docs/` and curated module docs; `make docs` builds static site cleanly.
