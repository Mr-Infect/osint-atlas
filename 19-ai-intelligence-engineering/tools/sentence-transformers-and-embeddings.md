# Tool Guide: Sentence Transformers & Dense Embedding Backends

- **Purpose**: Bi-encoder neural networks mapping variable-length passages into normalized dense vectors for cosine retrieval.
- **Official Documentation**: https://www.sbert.net/ (Apache 2.0 License, accessed `2026-12-18`).
- **Offline OSINT-ATLAS Alternative**: [`DeterministicHashEmbedder`](../../tools/osint_atlas/ai/embeddings/embedder.py) and optional `OllamaEmbedder` keep Profile 1 installations zero-torch while maintaining normalized cosine APIs.

## Key Engineering Practices

1. Prefix retrieval queries vs passages when asymmetric bi-encoders (e.g., E5 / BGE families) require `"query: ..."` vs `"passage: ..."`.
2. Re-index your entire vector store whenever changing embedding models—vectors from incompatible spaces cannot be compared mathematically.
3. Combine dense embeddings with SQLite FTS5 sparse search (`HybridRetriever`) so exact IPs, CVEs, and registry IDs never get blurred away.
