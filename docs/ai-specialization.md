# AI Intelligence Engineering Specialization (Phase 7)

**Classification**: Advanced Supplementary Specialization (`SUPP-AI-A`, `SUPP-AI-B`, `SUPP-AI-C`)  
**Curriculum Notice**: Modules 18–20 extend OSINT-ATLAS beyond the publicly documented GIAC GOSI certification objectives and SANS SEC497 baseline. They are **not** official certification exam requirements.

## Five AI Role Pathways

1. **AI-Assisted OSINT Analyst** (`A-01`, `A-06`, `A-09`, `B-01`, `C-05`, `LAB-AI-03`, `LAB-AI-09`) — Evidence-grounded querying, contradiction inspection, selective abstention, and citation auditing.
2. **RAG & Retrieval Engineer** (`A-02`, `A-07`, `B-02`–`B-04`, `LAB-AI-05`–`08`) — Provenance chunking, SQLite FTS5 + dense vector hybrid search, RRF fusion, and `Precision@k`/`Recall@k`/`MRR`/`nDCG` tuning.
3. **GraphRAG & Knowledge Engineer** (`B-05`, `B-06`, `LAB-AI-10`–`12`) — Entity-relationship schema extraction paired with quarantined `ai_inferred_candidate` graph promotion gates.
4. **Agentic Workflow & MCP Engineer** (`B-08`–`B-12`, `LAB-AI-14`–`17`) — 12 typed case-scoped tools, read-only JSON-RPC 2.0 MCP server, and bounded 8-agent orchestration ending at human approval.
5. **AI Security & Evaluation Engineer** (`A-08`, `C-01`–`C-08`, `LAB-AI-18`–`20`, `CAP-P7-01`) — OWASP LLM / MITRE ATLAS defenses, injection quarantine, zero-telemetry logging, and `ATLAS-INTEL-BENCH` verification.

## Execution Mode Transparency

- **Deterministic CPU Mock Mode (`mock_deterministic_cpu`)**: Runs 100% of unit tests, integration tests, all 20 AI labs, `CAP-P7-01`, and the 300-task `ATLAS-INTEL-BENCH` offline inside `.venv`.
- **Optional Live Local Inference (`local_ollama` / `llama.cpp`)**: Connects cleanly over loopback `127.0.0.1:11434` when a local user daemon runs, strictly enforcing explicit URL allowlisting and hardware Profile bounds (`Profiles 1–5`).
