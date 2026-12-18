# Lesson B-02: Document Ingestion and Provenance-Preserving Chunking

**Module**: `19-ai-intelligence-engineering` | **Track**: Advanced Supplementary Specialization (`SUPP-AI-B`)  
**Code Implementation**: [`chunk_evidence_document`](../../tools/osint_atlas/ai/chunking/chunker.py) & [`EvidenceIngestionPipeline`](../../tools/osint_atlas/ai/ingestion/pipeline.py)

![Provenance-Preserving Chunking Pipeline](../assets/chunking-provenance-pipeline.svg)

## 1. Why Naive Fixed-Size Splitting Corrupts Intelligence Evidence

Splitting scraped HTML or legal PDFs rigidly every 500 characters cuts mid-IP (`198.51.` | `100.42`), severs company names from registration numbers, and strips which primary document (`EV-*`) produced the sentence. Without unbroken chunk provenance, retrieved excerpts turn into orphan snippets that fail verification.

## 2. Structural Chunking Strategies Compared

| Strategy | Mechanism | Strength | Risk |
| --- | --- | --- | --- |
| **Sentence-Aware Sliding Window** | Breaks near `\n\n` or `.!?` with `overlap_chars` | Keeps indicators & dates intact across windows | Still splits multi-paragraph tables |
| **Parent-Child Retrieval** | Embed small granular chunks (`~300–500` chars) linked to `parent_doc_id` | High embedding specificity + full parent expansion on hit | Larger prompt token consumption |
| **Semantic Break Chunking** | Splits when embedding shift exceeds threshold | Adapts to topic shifts inside long reports | Extra embedding pass during ingestion |

OSINT-ATLAS implements **Sentence-Aware Overlapping Windows + Exact SHA-256 Chunk Deduplication + Parent ID Tracking** in `chunk_evidence_document()`.

## 3. Metadata Inheritance & Exact Deduplication

Every `EvidenceChunk` carries immutable provenance fields:
- `chunk_id`: `{doc_id}#c{idx:03d}-{sha256[:8]}`
- `evidence_id` and `parent_doc_id`: Foreign trace to `evidence_objects`
- `case_id`: Mandatory multi-case isolation key
- `char_start`, `char_end`, `content_hash`: Byte/character audit span
- `metadata`: Source ID and Admiralty grade (`reliability + credibility`)

Deduplicating exact `content_hash` segments within a document drops redundant web navigation footers while preserving legitimate multi-document repetition count across independent sources.

## 4. Authoritative References

1. SQLite Full-Text Search (FTS5) Specification. https://www.sqlite.org/fts5.html (Accessed 2026-12-18).
2. Gao, Y. et al. "Retrieval-Augmented Generation for Large Language Models: A Survey." 2024. https://arxiv.org/abs/2312.10997 (Accessed 2026-12-18).
