# OSINT-ATLAS

**Advanced Training, Learning, and Analysis System for Open-Source Intelligence**

**Project Scope**: Finalized at **8 Phases** (Maintenance Mode — No Phase 9 or Phase 10 Planned)

OSINT-ATLAS is an independent, free, open-source OSINT education platform, Python intelligence engineering toolkit, reproducible laboratory ecosystem, and GIAC GOSI-aligned training resource designed so students, researchers, journalists, and cybersecurity analysts can build real investigative competence without expensive commercial paywalls or proprietary hardware.

> **Independent Certification Disclaimer**: OSINT-ATLAS is an independent community project. It is **not** affiliated with, sponsored by, endorsed by, or an official product of SANS Institute or GIAC. Alignment mappings against GIAC Open Source Intelligence (GOSI) objectives and the publicly documented SANS SEC497 syllabus are descriptive educational references only. Completing OSINT-ATLAS assessments or earning internal Skill Passport levels does **not** constitute an accredited credential and does **not** guarantee actual certification examination scores or employment outcomes.

---

## 1. Educational Mission & Target Audience
- **Free Educational Accessibility**: Zero mandatory commercial subscriptions, zero paid API keys, zero dedicated GPU or SDR hardware requirements.
- **Target Audience**: Self-paced students, cyber threat intelligence analysts, digital investigators, journalists, OSINT researchers, and engineers operating on `4–8 GB` RAM laptops (`Profile 1`) or larger workstations.
- **Evidence-Grounded Methodology**: Separates observed facts, primary artifacts (`SHA-256` custody), analytical judgments, competing hypotheses (ACH), and human approval gates.

## 2. Final Eight-Phase Development Scope & History
Development concluded cleanly across **8 phases**:
1. **Phase 1**: Orientation, governance, core curriculum mapping, `osint-hash`/`osint-meta`/`osint-manifest`/`osint-validate`/`osint-exam`, Modules `00`–`01`.
2. **Phase 2**: Privacy, OPSEC & Advanced Search (Modules `02`–`03`, loopback HTTP/DNS/EXIF demos, web archive/RSS utilities).
3. **Phase 3**: Data Collection, Digital Identity & SOCMINT (Modules `04`–`06`, ETL/SQLite pipelines, synthetic identity/social datasets, `CAP-P3-01`).
4. **Phase 4**: Multimedia, Geospatial & Infrastructure OSINT (Modules `07`–`08`, EXIF/pHash/OCR/UTM/NDVI, DNS/RDAP/CT/BGP/X.509/EML tools, `CAP-P4-01`).
5. **Phase 5**: Corporate, Dark Web & Wireless Technical OSINT (Modules `09`–`11`, isolated dark-web Cyber Range, STIX/UTXO tools, hardware-free SigMF IQ/FFT utilities, `CAP-P5-01..03`).
6. **Phase 6**: Intelligence Analysis, Professional Reporting & Python Engineering (Modules `12`–`14`, ACH/Bayes/source eval/timeline engines, CAS, unified SQLite FTS5 DB, 12-view Workbench, `CAP-P6-01`).
7. **Phase 7**: Artificial Intelligence & AI Intelligence Engineering (Modules `18`–`20` supplementary `SUPP-AI-A/B/C`, pure-Python + optional `Ollama`, Hybrid RRF RAG, GraphRAG candidate quarantine, 12 typed tools, MCP JSON-RPC 2.0 server, 8-agent runtime, `300`-task `ATLAS-INTEL-BENCH`, 14 AI Workbench views, `CAP-P7-01`).
8. **Phase 8**: Ten Professional Intelligence Specializations (`specializations/`), 100-pt portfolio projects, DARKINT small/medium/large synthetic generator & Underground Observatory, ATLAS Skill Passport (`osint-skill-passport`), and 10 specialization Workbench workspaces.

## 3. Core Curriculum, Supplementary AI & Specializations

- **Core Modules (`00`–`14` + `16-capstone-investigations/`)**: `197` foundational & core domain lessons (`16` top-level directories covering Orientation, Intelligence Fundamentals, OPSEC, Search, Collection/ETL, Identity, SOCMINT, Multimedia/GEOINT, Network/Infra, Corporate, Dark Web, Wireless, Analysis/SATs, Python Engineering, Reporting Templates, and `CAP-P3-01`–`CAP-P7-01`).
- **Supplementary AI Track (`18`–`20`, `SUPP-AI-A/B/C`)**: `30` chapters covering AI/ML math, Transformer attention, quantization profiles, RAG/GraphRAG, MCP servers, bounded multi-agent pipelines, OWASP LLM/MITRE ATLAS controls, and AI evaluation.
- **Ten Professional Specializations (`specializations/`)**:
  1. `CTI` — Cyber Threat Intelligence (`ATLAS Threat Intelligence Operations Center`)
  2. `DARKINT` — Dark Web Intelligence (`Underground Intelligence Observatory`)
  3. `GEOINT` — Geospatial Intelligence (`ATLAS Humanitarian Geospatial Dashboard`)
  4. `FININT` — Corporate & Financial Intelligence (`ATLAS Corporate Intelligence Workbench`)
  5. `DFIR-OSINT` — Digital Forensics & Investigative OSINT (`ATLAS Digital Evidence Investigation Suite`)
  6. `CYBER-INT` — Cybersecurity & Infrastructure (`ATLAS Defensive Exposure Intelligence Platform`)
  7. `HR-INT` — Human Rights & Humanitarian Intelligence (`ATLAS Humanitarian Evidence Observatory`)
  8. `AI-INT` — AI Intelligence Engineering (`ATLAS AI Intelligence Research Platform`)
  9. `INFO-INT` — Disinformation & Multimedia Integrity (`ATLAS Information Integrity Observatory`)
  10. `TECH-INT` — Wireless & Technical Intelligence (`ATLAS Spectrum Intelligence Workbench`)

## 4. Intelligence Engineering, AI, Labs, Assessments & Portfolios
- **Verified Repository Totals**: `287` lessons/chapters (`110,614` measured words), `148` practical labs (`108` module + `40` specialization), `7` integrated capstones, `10` portfolio projects, `65` case studies, `30` formal specialization SOPs, `91` educational SVGs, `130` Python modules (`21,988` LOC), `86` registered CLI commands, and `1,206` original assessment questions (`756` GOSI-aligned + `150` `SUPP-AI` + `300` `SPEC-*`), plus `300` separated `ATLAS-INTEL-BENCH` evaluation tasks.
- **GOSI Mock Separation**: Core certification practice isolates strictly to published objectives using `.venv/bin/osint-exam --gosi-only`.
- **Internal Skill Passport**: Tracks self-paced learner progress across internal competency Levels `1–5` (`osint-skill-passport`) using non-PII aliases.

## 5. Repository Structure
```text
osint-atlas/
├── 00-course-orientation/ .. 14-professional-intelligence-reporting/
├── 16-capstone-investigations/          # CAP-P3-01 .. CAP-P7-01
├── 18-ai-and-llm-foundations/           # Supplementary AI Track (SUPP-AI-A)
├── 19-ai-intelligence-engineering/      # Hybrid RAG, GraphRAG, MCP, Agents & Benchmark
├── 20-ai-security-and-evaluation/       # OWASP/ATLAS Defenses, Policies & Eval
├── specializations/                     # CTI, DARKINT, GEOINT, FININT, DFIR-OSINT,
│                                        # CYBER-INT, HR-INT, AI-INT, INFO-INT, TECH-INT
├── tools/osint_atlas/                   # Core Python package + ai/ + specializations/
├── tests/                               # 34 automated test modules
├── docs/ & mkdocs.yml                   # Static documentation website
├── AGENTS.md, BUILD_PLAN.md, PROGRESS.md, PROJECT_SUMMARY.md
├── CURRICULUM_MAP.md, curriculum-map.json, SOURCES.md, ETHICS.md
└── pyproject.toml, Makefile
```

## 6. Installation, Quick Start & Documentation Site

Requires Python >= 3.10. Always run inside `.venv`:

```bash
# Install editable package into .venv (using uv or pip)
python3 -m venv .venv
uv pip install --python .venv/bin/python -e ".[dev,docs]"

# Run automated tests, curriculum validation, & assessment engine
.venv/bin/pytest
.venv/bin/osint-validate --repo-root .
.venv/bin/osint-exam --gosi-only --count 25
.venv/bin/osint-exam --list-stats

# Launch local ATLAS Workbench (127.0.0.1 only, deterministic demo seed)
.venv/bin/osint-workbench --seed-demo --port 8765

# Build static documentation site cleanly
.venv/bin/osint-docs-sync --repo-root .
.venv/bin/mkdocs build --strict
```

## 7. Hardware & Software Requirements
- **Minimum (`Profile 1`)**: `4–8 GB` RAM CPU-only Linux, WSL2, or macOS workstation. Runs 100% of pure-Python utilities, SQLite/FTS5, deterministic RAG/agents, DARKINT simulations, SigMF IQ math, tests, and MkDocs builds offline.
- **Optional Local LLM Inference (`Profiles 2–4`)**: `16–32+ GB` RAM / Apple Silicon / `8+ GB` VRAM running local loopback `Ollama` or `llama.cpp` (`allow_remote=False` by default).

## 8. Ethical Boundaries, Licensing, Contributions & Known Limitations
- **Ethics ([`ETHICS.md`](ETHICS.md))**: No stalking, doxxing private persons, credential cracking, bypass of access controls, or distribution of real leaked credentials. All fixtures use synthetic organizations, RFC 2606 reserved domains (`example.org`, `*.test`), and RFC 5737 documentation IPs.
- **Licenses**: Educational prose & documentation under **CC BY-SA 4.0** ([`LICENSE-CONTENT`](LICENSE-CONTENT)); software & scripts under **MIT License** ([`LICENSE-CODE`](LICENSE-CODE)).
- **Maintenance Contributions ([`CONTRIBUTING.md`](CONTRIBUTING.md))**: Scope is finalized at Phase 8; bug fixes, security patches, and doc clarifications are welcome.
- **Known Limitations**: Labs and benchmarks execute on deterministic offline fixtures (`mock_deterministic_cpu` for automated AI checks); external live SaaS integrations and independent human SME academic review are not included.
