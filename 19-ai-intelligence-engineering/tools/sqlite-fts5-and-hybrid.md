# Tool Guide: SQLite FTS5 & Hybrid RRF Search

- **Official Documentation**: https://www.sqlite.org/fts5.html (Public Domain, accessed `2026-12-18`).
- **Role in OSINT-ATLAS**: Phase 6 `intel_db.py` creates native SQLite FTS5 virtual tables over `evidence_objects` and observations; Module 19 [`HybridRetriever`](../../tools/osint_atlas/ai/retrieval/hybrid_retriever.py) fuses exact BM25/FTS5 rankings with normalized dense vectors using Reciprocal Rank Fusion ($k=60$).

## Why Hybrid Search Matters in Intelligence

Pure semantic search frequently returns near-miss synonyms when querying `198.51.100.42` or `AS64512`, while pure FTS5 misses conceptual matches (`"shell ownership"` vs `"beneficial nominee control"`). RRF unifies both without fragile score-normalization weights.
