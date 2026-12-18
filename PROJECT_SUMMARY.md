# OSINT-ATLAS Final Project Summary (`PROJECT_SUMMARY.md`)

**Date**: `2026-12-18`  
**Project Status**: **Finalized at Phase 8** (`8` phases complete; original Phases 9 and 10 cancelled).  
**Maintenance Status**: Open to bug fixes, security patches, documentation corrections, and community maintenance.

## 1. Final Scope & Architecture
OSINT-ATLAS is an open-source, self-paced Open-Source Intelligence (OSINT) curriculum, reproducible laboratory suite, local-first Python toolkit, AI-assisted intelligence workbench, and ten-track professional specialization library. It separates descriptive alignment with public GIAC GOSI objectives (`GOSI-OBJ-01`–`06`) from advanced supplementary AI engineering (`Modules 18–20`) and ten applied specializations (`specializations/`).

## 2. Verified Final Repository Statistics
- **Core & Supplementary Modules**: `19` (`00`–`14`, `16-capstone-investigations`, `18`–`20`)
- **Professional Specializations**: `10` (`CTI`, `DARKINT`, `GEOINT`, `FININT`, `DFIR-OSINT`, `CYBER-INT`, `HR-INT`, `AI-INT`, `INFO-INT`, `TECH-INT`)
- **Educational Content**: `287` Markdown chapters/lessons (`110,614` words), `91` SVG diagrams, `65` case studies, `30` formal SOPs
- **Hands-On Verification**: `148` practical labs (`108` module + `40` specialization), `7` integrated capstones (`CAP-P3-01`–`CAP-P7-01`), `10` 100-point portfolio projects
- **Assessments & Benchmarks**: `1,206` verified practice questions (`756` GOSI-aligned, `150` `SUPP-AI`, `300` `SPEC-*`), plus `300` held-out/dev tasks in `ATLAS-INTEL-BENCH`
- **Software Package**: `130` Python files inside `tools/osint_atlas/` (`21,988` LOC), `86` CLI entry points in `pyproject.toml`, `34` test files

## 3. Software & Platform Capabilities
- **Core Evidence & Analysis Toolkit**: SHA-256 CAS (`evidence_cas.py`), SQLite + FTS5 schema (`intel_db.py`), ACH matrix (`ach_engine.py`), Bayesian/source circularity (`bayesian_analyzer.py`, `source_eval.py`), timeline reconstructor (`timeline_reconstructor.py`), STIX 2.1 (`dw_stix_engine.py`), deterministic reporting (`report_engine.py`).
- **ATLAS Intelligence Workbench (`osint-workbench`)**: Localhost `127.0.0.1` OpenAPI REST service & Jinja2 HTML UI combining 12 core views, 14 AI views (`/api/ai/*`), and 10 functional Specialization Workspaces (`/api/specializations*`).
- **AI Intelligence Stack (`tools/osint_atlas/ai/`)**: BPE/attention math, deterministic hash embeddings & optional loopback `Ollama`, provenance chunking, RRF hybrid retrieval & reranking, GraphRAG candidate edge quarantine, 12 typed tools, JSON-RPC 2.0 MCP server, bounded 8-agent runtime, OWASP/ATLAS security scanning, and secret-redacting local trace logging.
- **Specialization Engines (`tools/osint_atlas/specializations/`)**: `osint-skill-passport` (internal Levels `1–5`), `osint-darkint-gen` (`Small`/`Medium`/`Large` synthetic datasets), `observatory.py` (5-state claim classification), and domain math/redaction/DSP analyzers.

## 4. Usage & Verification Commands
```bash
.venv/bin/pytest
.venv/bin/osint-validate --repo-root .
.venv/bin/osint-exam --gosi-only --count 25
.venv/bin/osint-docs-sync --repo-root . && .venv/bin/mkdocs build --strict
```

## 5. Known Limitations & Governance
- Deterministic offline fixtures (`*.example.org`, `*.test`, `198.51.100.0/24`) substitute for paid APIs and live commercial platforms.
- `SEC497-S6-01` remains `partially_implemented` cleanly reflecting cancellation of `17-certification-preparation/` and non-reliance on external enterprise CTF infrastructure.
- Content and code passed automated verification inside `.venv`; independent external academic or human SME accreditation has not been performed.
- **Licenses**: Educational content under CC BY-SA 4.0 ([`LICENSE-CONTENT`](LICENSE-CONTENT)); Python software under MIT License ([`LICENSE-CODE`](LICENSE-CODE)).
