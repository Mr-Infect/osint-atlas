# Curriculum Coverage Matrix (`CURRICULUM_MAP.md`)

- **Verification Date**: `2026-12-18` (Finalized Eight-Phase Scope)
- **Machine-Readable Source**: [`curriculum-map.json`](curriculum-map.json)

> **Official References (Descriptive Alignment Only)**:
> - **GIAC GOSI**: <https://www.giac.org/certifications/open-source-intelligence-gosi> (75 questions, 2 hours, 69% minimum passing score; verified 2026-12-16).
> - **SANS SEC497**: <https://www.sans.org/cyber-security-courses/practical-open-source-intelligence> (6 sections, 29 hands-on labs listed on public course page; verified 2026-12-16).

Coverage statuses are strictly calculated from verified deliverables on disk via `.venv/bin/osint-validate --repo-root .`. Core certification competencies are separated transparently from advanced engineering specialization material (`Module 13 SQLite/CAS/API/Phase 7 Contracts`, `Module 10 STIX/UTXO`, `Module 11 DSP/SigMF`).

## 1. GIAC GOSI Published Objectives Mapping

| Objective ID | Published Objective | Target Modules | Verified Deliverables (Phases 1–6) | Status | Identified Gaps |
|---|---|---|---|---|---|
| `GOSI-OBJ-01` | OSINT Methodology | `00`, `01`, `03`, `12`, `14`, `16` | Modules `00`/`01`/`03`/`12`/`14` + `CAP-P3-01`..`CAP-P6-01`, `osint-source-eval`, `osint-ach`, `osint-report-gen` | `technically_verified` | External academic/SME review not performed; offline `osint-exam --gosi-only` covers drill assessment without standalone Module 17 |
| `GOSI-OBJ-02` | Privacy and Operational Security Fundamentals | `00`, `02`, `10`, `14-09` | Modules `00`, `02`, `10` (`10-01`–`10-10`, Cyber Range), `14-09` TLP 2.0 governance | `technically_verified` | Tor/onion experiments execute deterministically on local Cyber Range; external SME review not performed |
| `GOSI-OBJ-03` | Searching, Collecting, and Processing Data | `03`, `04`, `07`, `13`, `workbench` | Modules `03`, `04`, `07`, `13` (`58` lessons, `26` labs + `LAB-12-04` + `LAB-14-04`, `28` tools, FTS5/CAS/ETL/Workbench API) | `technically_verified` | Optional distributed tools (`DuckDB`, `PostgreSQL`, `OpenSearch`) non-blocking; external SME review not performed |
| `GOSI-OBJ-04` | Investigating People | `05`, `06`, `12-08` | Modules `05`, `06` + `12-08` reversible entity resolution, `9` verified labs + `CAP-P3-01` | `technically_verified` | Live social APIs simulated offline; external SME review not performed |
| `GOSI-OBJ-05` | Network Data and Infrastructure Analysis | `08`, `10` (supp.), `11`, `12-09..10` | Modules `08`, `11` + `12-09..10` (`32` lessons, `15` labs + `LAB-12-05..06`, `17` Python tools, `intel-graph`, `timeline`) | `technically_verified` | Hardware-free offline SigMF IQ & PCAP fixtures; external SME review not performed |
| `GOSI-OBJ-06` | Investigating Businesses | `09`, `10`, `12-11`, `14-05..06` | Modules `09`, `10`, `12-11`, `14-05..06`, `14`+ verified core/threat labs, `CAP-P5-01..02`, Cyber Range, `20` templates | `technically_verified` | Synthetic/loopback fixtures; external SME review not performed |

## 2. Publicly Documented SEC497 Syllabus Topics

| Topic ID | Public Section | Public Topic | Mapped Modules | Status |
|---|---|---|---|---|
| `SEC497-S1-01`..`S1-05` | Section 1 | Managing Attribution, Malware Safety, Canaries, Evidence Capture, Linux CLI | `00`, `02` | `technically_verified` |
| `SEC497-S2-01`..`S2-06` | Section 2 | Search, Web Extraction, Metadata, Reverse Image, Facial Rec Concepts, Translation | `03`, `04`, `07` | `technically_verified` |
| `SEC497-S3-01`..`S3-05` | Section 3 | Usernames, Cryptographic Proofs (PGP `05`/`10`), Email, Social Platforms, Bots | `05`, `06`, `08`, `10` | `technically_verified` |
| `SEC497-S4-01`..`S4-06` | Section 4 | IP Research, WHOIS/RDAP, DNS, Subdomains/Visual Recon, Censys/Shodan, Cloud Storage | `08` | `technically_verified` |
| `SEC497-S5-01` | Section 5 | Business & Corporate Intelligence | `09` | `technically_verified` |
| `SEC497-S5-02` | Section 5 | Wireless & Technical OSINT | `11` | `technically_verified` |
| `SEC497-S5-03` | Section 5 | Bulk Data Triage & Automation | `04`, `13` | `technically_verified` |
| `SEC497-S5-04` | Section 5 | Tor and PGP | `10` | `technically_verified` |
| `SEC497-S5-05` | Section 5 | Breach Data Exposure Assessment | `05`, `10` | `technically_verified` |
| `SEC497-S6-01` | Section 6 | Capture the Flag / Threat Assessment Capstone (`CAP-P3-01`, `CAP-P4-01`, `CAP-P5-01..03`, `CAP-P6-01`, `CAP-P7-01`) | `16` | `partially_implemented` |

## 3. Advanced Supplementary AI Specialization (`SUPP-AI-A/B/C`)

> **Important Boundary**: Modules `18`, `19`, and `20` are advanced engineering specialization tracks. They are **not** official GIAC GOSI certification objectives or official SANS SEC497 course requirements.

| Track ID | Module | Focus | Verified Deliverables (Phase 7) | Status |
|---|---|---|---|---|
| `SUPP-AI-A` | `18-ai-and-llm-foundations` | Math, BPE, Transformer Attention, Local Inference, Prompting | `10` lessons, `8` SVGs, `10` templates, `5` tool guides, `4` verified labs (`LAB-AI-01..04`), `50` questions | `technically_verified` |
| `SUPP-AI-B` | `19-ai-intelligence-engineering` | Hybrid RRF RAG, GraphRAG Candidate Edges, 12 Tools, MCP, 8 Agents | `12` lessons, `6` SVGs, `6` tool guides, `13` verified labs (`LAB-AI-05..17`), `300`-task `ATLAS-INTEL-BENCH`, `60` questions | `technically_verified` |
| `SUPP-AI-C` | `20-ai-security-and-evaluation` | OWASP LLM/MITRE ATLAS, Injection/Poisoning, Hallucination Audit, Governance | `8` lessons, `4` SVGs, `4` governance policies, `8` case studies, `3` verified labs (`LAB-AI-18..20`), `CAP-P7-01`, `40` questions | `technically_verified` |

## 4. Ten Professional Specializations (`specializations/`, Phase 8)

> **Important Boundary**: All ten tracks under `specializations/` represent advanced internal domain specializations (`30` questions each, `60` chapters, `40` labs, `30` SOPs, `20` case studies, `10` portfolio projects) and are **not** official SANS/GIAC requirements. Development scope concluded cleanly at Phase 8 (`6/6` GOSI `technically_verified`; `1,206` verified quiz items total).
