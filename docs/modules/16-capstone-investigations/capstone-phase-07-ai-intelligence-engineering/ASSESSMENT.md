# Capstone Assessment Rubric — `CAP-P7-01` (100 Points Total)

| Section | Competency Verified | Points |
| --- | --- | --- |
| 1. Evidence & CAS Integrity | Evidence objects ingested preserving SHA-256 checksums & `case_id` scoping | 10 |
| 2. Provenance Chunking & Embedding | Chunks linked cleanly to parent docs & `EV-*` keys without duplication bugs | 10 |
| 3. Hybrid FTS5 + Vector RRF Retrieval | Hybrid search ranks target registry fixture #1 (`Recall@3 = 1.0`, `MRR = 1.0`) | 10 |
| 4. GraphRAG Separation & Approval | Candidate edge quarantined (`ai_inferred_candidate`) until reviewer promotion | 15 |
| 5. MCP Server & Typed Tools | 12 tools operational over JSON-RPC 2.0; cross-case URI blocked (`-32602`) | 15 |
| 6. Bounded 8-Agent Workflow | Runs cleanly through `CriticAgent` terminating at `pending_human_approval` | 15 |
| 7. Injection & Hallucination Defenses | Prompt-injection canary logged; fabricated `EV-999` rejected by `audit_generated_claims` | 10 |
| 8. Local Benchmark & Telemetry Hygiene | `ATLAS-INTEL-BENCH` split isolation passes; `external_telemetry=False` | 5 |
| 9. Final Intelligence & AI Report | Citation-backed summary separates Observed Facts from Candidate Judgments | 10 |
| **Total** | | **100** |
