# Chapter 13-10: Search Indexing, BM25 & TF-IDF Retrieval

- **Alignment**: `GOSI-OBJ-03` (`SEC497-S5-03` automation triage foundations + Supplementary Engineering Specialization)
- **Execution Mode**: `Local processing` (`<= 8 GB RAM`, stdlib + SQLite + `.venv`)

![Architecture](../assets/inverted-fts5-search.svg)

## Engineering Walkthrough & Architecture

Inverted indexes map terms -> document posting lists, cutting corpus lookups from full linear scans to milliseconds. `osint-corpus` pairs SQLite `FTS5` `bm25()` full-text queries cleanly with explainable pure-Python `TF-IDF` cosine scoring (`matched_terms`)—delivering deterministic retrieval contracts ready for Phase 7 without any heavy vector DB overhead.

## Commands & Verification (`Local processing`)

```bash
.venv/bin/osint-db --db lab-work/demo.sqlite migrate
.venv/bin/osint-run-pipeline 12-intelligence-analysis-and-reporting/datasets/m12_sources.json --case-id DEMO
.venv/bin/osint-corpus "anon_paste_W" --db lab-work/atlas_intel.sqlite
```

## Security & Legal Guardrails
- Never fetch external non-allowlisted URLs automatically, bypass CAPTCHAs, execute evidence scripts, or deserialize untrusted pickles.

## Authoritative References
- [Module 13 Sources](../references/SOURCES.md)
