# Tool Guide: Vector Stores (FAISS, Chroma, Qdrant, pgvector, SQLite Store)

- **Official References (Accessed `2026-12-18`)**: FAISS (MIT, https://github.com/facebookresearch/faiss), Chroma (Apache 2.0, https://docs.trychroma.com/), Qdrant (Apache 2.0, https://qdrant.tech/documentation/), pgvector (PostgreSQL License, https://github.com/pgvector/pgvector).

## Architecture Comparison for OSINT Investigations

| Backend | Indexing Method | Case Isolation & ACID | Recommended Hardware Profile |
| --- | --- | --- | --- |
| **OSINT-ATLAS `LocalVectorStore`** | Exact SQLite scan (`ai_vector_chunks`) | Mandatory `case_id` SQL filter + portable single file | Profile 1–4 (< 100k chunks; zero extra dependencies) |
| **FAISS** | Flat / IVF / HNSW C++ | Requires external metadata store | Offline batch similarity > 1M vectors |
| **Qdrant / pgvector** | HNSW + filtered payload | First-class multi-tenant / SQL transactional ACID | Shared team / Profile 5 server deployments |
| **Chroma** | Local SQLite + HNSW | Built-in collection scoping | Local Python notebook prototyping |

**Rule**: For typical OSINT cases (<50,000 chunks), exact scan inside SQLite completes in milliseconds with 100% recall—no approximate HNSW parameter tuning required!
