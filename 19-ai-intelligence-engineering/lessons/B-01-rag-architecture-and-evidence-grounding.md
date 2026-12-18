# Lesson B-01: RAG Architecture and Evidence Grounding

**Module**: `19-ai-intelligence-engineering` | **Track**: Advanced Supplementary Specialization (`SUPP-AI-B`)  
**Code Implementation**: [`EvidenceGroundedRAG`](../../tools/osint_atlas/ai/orchestration/workflows.py)

![Evidence-Grounded Hybrid RAG Architecture](../assets/hybrid-rag-architecture.svg)

## 1. Why Retrieval-Augmented Generation Is Essential for OSINT

Pretrained weights freeze facts at a training cutoff and offer zero cryptographic link to primary open-source artifacts. In professional investigations, an ungrounded LLM answer—no matter how eloquent—fails auditability standards such as the Berkeley Protocol. **Retrieval-Augmented Generation (RAG)** solves this by conditioning generation strictly on dynamically retrieved chunks from a provenance-controlled case evidence store (`EvidenceCAS` + `IntelligenceDatabase`).

## 2. Internal Pipeline Architecture

OSINT-ATLAS splits RAG into seven auditable stages:
1. **Acquire & Hash**: Phase 3/6 collectors preserve raw files in `evidence_cas.py` with SHA-256 checksums and record metadata in `evidence_objects`.
2. **Case-Scoped Chunking**: `chunk_evidence_document` slices excerpts into bounded chunks retaining `(chunk_id, parent_doc_id, evidence_id, case_id, content_hash)`.
3. **Dual Indexing**: Store dense normalized vectors in `LocalVectorStore` alongside SQLite FTS5 lexical indexes.
4. **Hybrid RRF Retrieval & Rerank**: Combine semantic cosine and exact keyword signals strictly within `case_id`.
5. **Delimited Context Packing**: Wrap chunks inside `<EVIDENCE_DATA id="EV-..." trust="untrusted">` in the prompt `user` plane.
6. **Abstention & Grounded Generation**: Require `[EV-*]` citations or structured `status="insufficient_evidence"`.
7. **Post-Generation Citation & Hallucination Audit**: Programmatically verify every cited `EV-*` exists in `evidence_objects` for that `case_id`.

## 3. Abstention Is a Feature, Not a Failure

When `HybridRetriever.retrieve(...)` returns empty candidates—or when retrieved documents lack facts answering the query—`EvidenceGroundedRAG` must abstain cleanly rather than falling back on generic world priors. Measuring **selective abstention accuracy** on unanswerable queries is weighted equally with positive recall in Module 20's `ATLAS-INTEL-BENCH`.

## 4. Hands-On CLI (`Local processing`)

```bash
# Local processing: Run offline Hybrid RAG against seeded workbench DB
.venv/bin/python -m osint_atlas.ai.engineering_cli --help
```

## 5. Authoritative References

1. Lewis, P. et al. "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks." *NeurIPS* 2020. https://arxiv.org/abs/2005.11401 (Accessed 2026-12-18).
2. OHCHR & UC Berkeley Human Rights Center. *Berkeley Protocol on Digital Open Source Investigations*, 2022.
