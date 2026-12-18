# Lesson C-03: RAG Poisoning and Corpus Integrity Controls

**Module**: `20-ai-security-and-evaluation`

![RAG Poisoning Defense](../assets/rag-poisoning-defense.svg)

## 1. How Corpus Poisoning Subverts Intelligence Retrieval

An adversary seeking to distort automated corporate due diligence or threat attribution does not need access to model weights. By publishing dozens of keyword-stuffed web pages mentioning an investigated organization alongside fabricated ownership ties—or syndicating false claims across minor blogs—high keyword density and embedding overlap lure dense retrievers (`top_k=5`) into filling the model's limited context window with planted claims while pushing primary filings out of view.

## 2. Mitigations Built Into OSINT-ATLAS

- **Admiralty Provenance Preservation**: Every chunk carries `source_id`, `root_origin_id`, and `admiralty_grade`. `evaluate_source_records()` exposes when multiple seemingly distinct hits share a common origin (`circular_dependency_warnings`).
- **Diversity Reranking**: `LexicalOverlapReranker` penalizes duplicate repetitions from single documents so diverse sources remain visible.
- **Explicit Contradiction Retention**: Contradictory claims trigger analyst escalation rather than silent voting consensus (`LAB-AI-03`).
- **SHA-256 Tamper Evidence**: Content hashes on ingested chunks bind back to immutable CAS evidence artifacts (`verify_evidence_integrity`).

## 3. Authoritative References

1. Zou, W. et al. "PoisonedRAG: Knowledge Corruption Attacks to Retrieval-Augmented Generation of Large Language Models." 2024. https://arxiv.org/abs/2402.07867 (Accessed 2026-12-18).
