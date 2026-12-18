# Changelog

All notable changes to OSINT-ATLAS are documented in this file.

## [0.8.1] - 2026-12-18 (Project Consolidation: Development Scope Finalized at Phase 8)
### Changed
- Formally consolidated OSINT-ATLAS as a finalized **eight-phase** open-source educational platform; cancelled original planned Phases 9 and 10 (`17-certification-preparation/` and separate release phase).
- Updated governance and project overview files (`README.md`, `AGENTS.md`, `BUILD_PLAN.md`, `PROGRESS.md`, `CURRICULUM_MAP.md`, `curriculum-map.json`, `PROJECT_SUMMARY.md`, and `docs/*.md`) to reflect actual verified Phase 1–8 counts and maintenance-only status.
- Removed stale references to `17-certification-preparation/` and `15-specialization-tracks/` while preserving all 19 core/AI modules, all 10 domain specializations (`specializations/`), all software packages, and historical changelog entries.

## [0.8.0] - 2026-12-18 (Phase 8: Ten Professional Specializations, Observatory, Workspaces & Skill Passport)
### Added
- **10 Complete Specializations (`specializations/`)**: `CTI`, `DARKINT`, `GEOINT`, `FININT`, `DFIR-OSINT`, `CYBER-INT`, `HR-INT`, `AI-INT`, `INFO-INT`, and `TECH-INT`—each containing core governance/methodology/ethics/tool/career (`NICE` + `ENISA ECSF`) docs, 6 chapters (`60` total), 3 15-section SOPs (`30` total), 2 analytical case studies (`20` total), 4 runnable labs (`40` total), 1 integrated 100-pt portfolio project (`10` total), SVG diagram, and 30 unique questions (`300` total, excluded cleanly from `--gosi-only`).
- **Software Integrations (`tools/osint_atlas/specializations/`)**:
  - `skill_passport.py` (`osint-skill-passport`): Non-accredited internal educational Levels `1–5` tracking, JSON/MD export, and remediation queues.
  - `darkint_gen.py` (`osint-darkint-gen`) & `observatory.py`: Deterministic Small (`100/1000/100/50/500`), Medium, and Large DARKINT dataset engine + committed `small/` fixture + Underground Observatory 5-state exposure classifier and UTXO graph checks.
  - `workspaces.py` & `workbench_server.py`: 10 functional Specialization Workspaces + REST endpoints (`/api/specializations*`) supporting Sigma log matching, WGS84/NDVI/NDWI, financial ratios & sanctions collision checks, magic-byte inspection, KEV+EPSS prioritization, witness PII redaction, and hardware-free complex IQ DFT/SNR estimation.

### Changed
- Updated `exam_engine.py` (`--gosi-only` separation + `specializations/` question discovery), `curriculum_validator.py`, `docs_sync.py`, `mkdocs.yml`, `pyproject.toml`, `SOURCES.md`, and `PROGRESS.md`.

## [0.7.0] - 2026-12-18 (Phase 7: AI Foundations, RAG, GraphRAG, MCP, Agents, Security & AI Workbench)
### Added
- **Module 18 (`18-ai-and-llm-foundations/`, `SUPP-AI-A`)**: 10 chapters, 8 SVGs, 5 tool guides, Profiles 1–5 & model decision methodologies, 10 versioned intelligence prompt templates, 4 verified labs (`LAB-AI-01`–`04`), and 50 questions (`AI-A-Q001`–`Q050`).
- **Module 19 (`19-ai-intelligence-engineering/`, `SUPP-AI-B`)**: 12 chapters, 6 SVGs, 6 tool guides, 13 verified labs (`LAB-AI-05`–`17`), `ATLAS-INTEL-BENCH` (`300` original dev/test tasks), and 60 questions (`AI-B-Q001`–`Q060`).
- **Module 20 (`20-ai-security-and-evaluation/`, `SUPP-AI-C`)**: 8 chapters, 4 SVGs, 4 organizational AI governance policies, 8 case studies (`cs-ai-01`–`08`), 3 verified labs (`LAB-AI-18`–`20`), and 40 questions (`AI-C-Q001`–`Q040`).
- **AI Engineering Package (`tools/osint_atlas/ai/`) & Workbench Extension**: Pure-Python deterministic + optional local `Ollama` providers, BPE & attention math, hash embeddings, provenance chunker, SQLite vector store, FTS5 hybrid RRF + reranker + IR metrics, GraphRAG candidate quarantine, structured extractor, 12 typed tools, JSON-RPC 2.0 MCP server, bounded 8-agent runtime, OWASP/ATLAS security & hallucination audits, secret-redacting local telemetry, 14 AI Workbench views & `/api/ai/*` endpoints, and 7 CLI tools (`osint-ai-*`).
- **Phase 7 Capstone (`capstone-phase-07-ai-intelligence-engineering/`)**: `CAP-P7-01` full-stack AI + Workbench + prompt-injection canary verification (`100/100`).

### Changed
- Updated `pyproject.toml`, `docs_sync.py`, `mkdocs.yml`, `docs/ai-specialization.md`, `SOURCES.md`, `CURRICULUM_MAP.md`, `curriculum-map.json`, and `PROGRESS.md`.

## [0.6.0] - 2026-12-18 (Phase 6: Advanced Analysis, Python Engineering, Reporting & ATLAS Workbench)
### Added
- **Module 12 (`12-intelligence-analysis-and-reporting/`)**: 12 lessons, 12 SVGs, SAT selection decision tree, 5 analytical CLIs (`osint-source-eval`, `osint-ach`, `osint-bayes`, `osint-intel-graph`, `osint-timeline`), datasets, 6 verified labs (`lab-12-01`–`lab-12-06`), and 50 questions (`M12-Q001`–`M12-Q050`).
- **Module 13 (`13-python-and-osint-automation/`)**: 14 lessons, 8 SVGs, 17 tool guides, 6 engineering & Phase 7 modules (`osint-schema-check`, `osint-cas`, `osint-db`, `osint-corpus`, `osint-run-pipeline`, `phase7_contracts.py`), 7 verified labs (`lab-13-01`–`lab-13-07`), and 60 questions (`M13-Q001`–`M13-Q060`).
- **ATLAS Intelligence Workbench & Deterministic Reporting**: `workbench_server.py` (`osint-workbench`) with 12-view Jinja2 XSS-escaped UI & OpenAPI `3.1` endpoints, plus `report_engine.py` (`osint-report-gen`) for citation validation and Markdown/HTML/JSON/STIX delivery.
- **Module 14 (`14-professional-intelligence-reporting/`)**: 10 lessons, 7 SVGs, 20 completed templates, 8 case studies (`cs-14-01`–`cs-14-08`), 5 verified labs (`lab-14-01`–`lab-14-05`), and 40 questions (`M14-Q001`–`M14-Q040`).
- **Integrated Capstone (`capstone-phase-06-all-source-intelligence/`)**: `CAP-P6-01` end-to-end Workbench + All-Source assessment.

### Changed
- Updated `docs_sync.py`, `mkdocs.yml`, `docs/workbench.md`, `docs/learning-pathways.md`, `CURRICULUM_MAP.md`, `curriculum-map.json` (`GOSI-OBJ-03` & `SEC497-S5-03` upgraded to `technically_verified`; all `6/6` GOSI objectives now `technically_verified`), `SOURCES.md`, and `PROGRESS.md`.

## [0.5.0] - 2026-12-18 (Phase 5: Corporate Intelligence, Dark Web Specialization & Wireless Technical OSINT)
### Added
- **Module 09 (`09-business-and-corporate-intelligence/`)**: 12 lessons (`09-01`–`09-12`), 11 tool guides, 4 SVGs, cheat sheet, corporate/sanctions fixtures, 4 Python CLIs (`osint-corp-norm`, `osint-corp-graph`, `osint-fin`, `osint-corp-dd`), 5 verified labs (`lab-09-01`–`lab-09-05`), 2 case studies (`cs-09-01`, `cs-09-02`), and 40 original questions (`M09-Q001`–`M09-Q040`).
- **Module 10 (`10-dark-web-intelligence/` — Flagship Specialization)**: 28 chapters (`10-01`–`10-28`), 5 deep technical sub-guides (`architecture/`, `threat-intelligence/`, `cryptocurrency-intelligence/`, `investigations/`, `commands/`), 11 tool guides, 8 SVGs, 15 SOPs, 12 report templates, 8 case studies (`cs-10-01`–`cs-10-08`), isolated 8-endpoint Cyber Range (`cyber-range/`), 10 Python CLIs (`osint-dw-*`), 14 verified labs (`lab-10-01`–`lab-10-14`), 120 M10 questions (`M10-Q001`–`M10-Q120`), plus a 40-question held-out Specialization Exam (`DW-SPEC-001`–`DW-SPEC-040`).
- **Module 11 (`11-wireless-and-technical-osint/`)**: 12 lessons (`11-01`–`11-12`), 13 tool guides, 9 SVGs, cheat sheet, pure-Python synthetic SigMF IQ + 802.11 PCAP datasets, 4 Python CLIs (`osint-rf-gen`, `osint-iq`, `osint-fft`, `osint-wifi`), 5 verified labs (`lab-11-01`–`lab-11-05`), 2 case studies (`cs-11-01`, `cs-11-02`), and 40 original questions (`M11-Q001`–`M11-Q040`).
- **Three Integrated Phase 5 Capstones (`16-capstone-investigations/`)**: `CAP-P5-01` (Corporate Due Diligence), `CAP-P5-02` (Flagship Dark Web Investigation, exact 8-category 100-pt rubric), and `CAP-P5-03` (Defensive Wireless Technical Audit).

### Changed
- Updated `docs_sync.py` & `mkdocs.yml` to sync `1,420` documentation files with Modules `09`, `10`, `11`, and `CAP-P5-01..03` navigation (`mkdocs build --strict` passing).
- Updated `CURRICULUM_MAP.md`, `curriculum-map.json`, `SOURCES.md`, and `PROGRESS.md` strictly from verified disk deliverables (`GOSI-OBJ-02`, `GOSI-OBJ-05`, `GOSI-OBJ-06`, and `SEC497-S3-02`, `S5-01`, `S5-02`, `S5-04`, `S5-05` upgraded to `technically_verified`).

## [0.4.0] - 2026-12-17 (Phase 4: Multimedia Intelligence, GEOINT & Infrastructure OSINT)
### Added
- **Module 07 (`07-image-video-and-geospatial-osint/`)**: 18 lessons (`07-01`–`07-18`), 23 tool guides, 6 SOP methodologies, 4 SVG diagrams, cheat sheet, synthetic geospatial/NDVI raster dataset, 8 verified labs (`lab-07-01`–`lab-07-08`), 3 case studies (`cs-07-01`–`cs-07-03`), and 60 original questions (`M07-Q001`–`M07-Q060`).
- **Module 08 (`08-network-and-infrastructure-osint/`)**: 18 lessons (`08-01`–`08-18`), 27 tool guides, 6 SOP methodologies, 4 SVG diagrams, cheat sheet, synthetic DNS/RDAP/BGP/CT/OpenSSL-PEM/EML datasets, 8 verified labs (`lab-08-01`–`lab-08-08`), 3 case studies (`cs-08-01`–`cs-08-03`), and 60 original questions (`M08-Q001`–`M08-Q060`).
- **Integrated Phase 4 Capstone (`16-capstone-investigations/capstone-phase-04-multimedia-infrastructure/`)**: `CAP-P4-01` cross-domain synthetic investigation covering perceptual hashing, video keyframes, OCR, UTM/GeoJSON, NDVI delta, RDAP, BGP ROV, OpenSSL X.509 chains, CT multi-tenant filtering, and `.eml` DMARC alignment.
- **Python Toolkit (`tools/osint_atlas/`)**: Added 16 Phase 4 modules (`image_metadata.py`, `perceptual_hash.py`, `image_dup_detector.py`, `video_inspector.py`, `ocr_pipeline.py`, `geo_coords.py`, `geojson_validator.py`, `raster_analyzer.py`, `dns_analyzer.py`, `rdap_processor.py`, `x509_inspector.py`, `ct_analyzer.py`, `email_forensics.py`, `asn_prefix_analyzer.py`, `infra_graph.py`, `infra_timeline.py`) cleanly integrated with unit/integration/lab tests.

### Changed
- Expanded `docs_sync.py` and `mkdocs.yml` to sync `922` documentation files with full Module 07/08/`CAP-P4-01` navigation (`mkdocs build --strict` passing).
- Updated `CURRICULUM_MAP.md`, `curriculum-map.json`, `SOURCES.md`, and `PROGRESS.md` strictly from verified disk deliverables (`GOSI-OBJ-05` & `SEC497-S2/S3/S4` topics updated cleanly).

## [0.3.0] - 2026-12-17 (Phase 3: Data Collection, Digital Identity & SOCMINT)
### Added
- **Module 04 (`04-data-collection-and-processing/`)**: 13 lessons (`04-01`–`04-13`), 14 tool guides, cheat sheet, SVG architecture diagram, 2 case studies (`cs-04-01`, `cs-04-02`), 6 verified labs (`lab-04-01`–`lab-04-06` including 100k-row SQLite lab), and 50 original questions (`M04-Q001`–`M04-Q050`).
- **Module 05 (`05-digital-identity-investigations/`)**: 13 lessons (`05-01`–`05-13`), 10 tool guides, cheat sheet, SVG ER diagram, committed synthetic Small identity dataset + generator (`small`/`medium`/`large`), 4 verified labs (`lab-05-01`–`lab-05-04`), 2 case studies (`cs-05-01`, `cs-05-02`), and 50 original questions (`M05-Q001`–`M05-Q050`).
- **Module 06 (`06-social-media-intelligence/`)**: 13 lessons (`06-01`–`06-13`), 13 tool guides & comparison matrices, cheat sheet, SVG graph diagram, committed synthetic Small social dataset + generator (`small`/`medium`/`large`), 5 verified labs (`lab-06-01`–`lab-06-05`), 2 case studies (`cs-06-01`, `cs-06-02`), and 50 original questions (`M06-Q001`–`M06-Q050`).
- **Integrated Mini-Capstone (`16-capstone-investigations/capstone-phase-03-intelligence-data-pipeline/`)**: `CAP-P3-01` multi-domain simulation (`capstone_server.py`, synthetic identity/social fixtures, 100-point rubric, instructor solution, end-to-end verifier).
- **Python Toolkit (`tools/osint_atlas/`)**: Added 14 Phase 3 utilities (`api_collector.py`, `json_normalizer.py`, `csv_cleaner.py`, `timestamp_utils.py`, `structured_extractor.py`, `evidence_pipeline.py`, `lab_http_server.py`, `identity_dataset_gen.py`, `entity_resolver.py`, `linkage_evaluator.py`, `social_dataset_gen.py`, `social_graph_analyzer.py`, `temporal_analyzer.py`, `narrative_analyzer.py`) with CLI entry points and test suites.

### Changed
- Expanded `docs_sync.py` and `mkdocs.yml` to sync and navigate `584` Markdown/SVG/assessment docs (`mkdocs build --strict` passing).
- Updated `curriculum-map.json` & `CURRICULUM_MAP.md` strictly from verified disk deliverables (`GOSI-OBJ-04` upgraded to `technically_verified`; `GOSI-OBJ-03` & SEC497 S2/S3/S5/S6 entries updated accurately).

## [0.2.0] - 2026-12-17 (Phase 2: Privacy, OPSEC & Advanced Search)
### Added
- **Module 02 (`02-privacy-and-operational-security/`)**: 13 lessons (`02-01`–`02-13`), 14 tool guides, 4 methodology workflows, 2 case studies (`cs-02-01`, `cs-02-02`), OPSEC cheat sheet, SVG diagram, 6 offline/loopback reproducible laboratories (`lab-02-01`–`lab-02-06`), and 40 original assessment questions.
- **Module 03 (`03-advanced-search-and-discovery/`)**: 13 lessons (`03-01`–`03-13`), comprehensive Search Operator Reference (verified vs. retired Google operators), 10 tool guides, 5 methodology workflows, 2 case studies (`cs-03-01`, `cs-03-02`), SVG diagram, 6 offline reproducible laboratories (`lab-03-01`–`lab-03-06`) with synthetic corpus, and 40 original assessment questions.
- **Python Toolkit (`tools/osint_atlas/`)**: Added 12 integrated modules (`http_analyzer.py`, `exposure_server.py`, `metadata_redactor.py`, `opsec_checklist.py`, `dns_log_analyzer.py`, `search_query_builder.py`, `url_normalizer.py`, `rss_collector.py`, `archive_parser.py`, `search_comparator.py`, `source_citation.py`, `docs_sync.py`) with CLI entry points and unit/integration tests.
- **MkDocs Full Integration**: Synchronized 288 educational files and assessment review pages into `docs/modules/` with complete sidebar navigation and internal link validation.

### Fixed
- Corrected cross-module relative links in `01-01` and `02-01` discovered during regression link validation.

## [0.1.0] - 2026-12-16 (Phase 1 Initial Batch)
### Added
- Repository governance, curriculum matrices, core toolkit (`osint-hash`, `osint-meta`, `osint-manifest`, `osint-validate`, `osint-exam`), Modules 00 and 01, 3 reproducible labs, and MkDocs setup.
