# Lesson B-12: End-to-End AI Intelligence Engineering Integration

**Module**: `19-ai-intelligence-engineering` | **Track**: Advanced Supplementary Specialization (`SUPP-AI-B`)

## 1. Combining Deterministic OSINT Foundations With AI Workflows

Every stage covered in Module 19 composes cleanly atop Phases 1–6:

1. **Collector & CAS (`osint-pipeline`, `evidence_cas.py`)** -> Captures raw web/corporate/DNS records with immutable SHA-256 digests.
2. **Intelligence Database (`intel_db.py`)** -> Normalizes cases, Admiralty sources, FTS5 records, entities, events, and hypotheses.
3. **Chunking & Hybrid RAG (`EvidenceIngestionPipeline`, `HybridRetriever`)** -> Splits excerpts preserving `EV-*` traceability and fuses semantic cosine with FTS5/BM25 via RRF.
4. **Structured Extraction & GraphRAG (`StructuredExtractor`, `AtlasGraphRAG`)** -> Extracts schema-validated IOCs and isolates candidate edges cleanly from observed graphs.
5. **Typed Tools & MCP (`IntelligenceToolRegistry`, `AtlasMCPServer`)** -> Exposes bounded, read-only default interfaces audited via JSONL telemetry.
6. **Bounded 8-Agent Loop (`MultiAgentOrchestrator`) -> `ATLAS Workbench`** -> Stages verified drafts cleanly for final human review and TLP-tagged PDF/HTML/Markdown emission (`report_engine.py`).

## 2. Production Operational Readiness Checklist

Before moving any AI-assisted pipeline into routine casework:
- Verify all retrieval metrics (`Precision@5`, `Recall@5`, `MRR`) cleanly on `ATLAS-INTEL-BENCH`.
- Verify zero cross-case leakage via `LAB-AI-15` isolation checks.
- Verify prompt-injection quarantine and HTML XSS escaping inside the Workbench UI (`Module 20`).

## 3. Authoritative References

1. Phase 6 Contracts: [`tools/osint_atlas/phase7_contracts.py`](../../tools/osint_atlas/phase7_contracts.py).
2. `ATLAS-INTEL-BENCH` Evaluation Suite (`19-ai-intelligence-engineering/benchmarks/`).
