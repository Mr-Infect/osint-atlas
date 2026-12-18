# Lesson B-03: Vector Stores and Hybrid RRF Retrieval

**Module**: `19-ai-intelligence-engineering` | **Track**: Advanced Supplementary Specialization (`SUPP-AI-B`)  
**Code Implementation**: [`LocalVectorStore`](../../tools/osint_atlas/ai/retrieval/vector_store.py) & [`HybridRetriever`](../../tools/osint_atlas/ai/retrieval/hybrid_retriever.py)

![Reciprocal Rank Fusion Diagram](../assets/rrf-fusion-diagram.svg)

## 1. Exact Scan vs. Approximate Nearest Neighbor (HNSW / IVF)

Vector databases scale via **Approximate Nearest Neighbor (ANN)** graphs such as **HNSW** (Hierarchical Navigable Small World) or **IVF-PQ** inverted lists. HNSW navigates multi-layer proximity graphs in $O(\log N)$ latency—ideal when indexing tens of millions of documents—at the cost of memory amplification and occasional recall drops under heavy metadata filtering ("pre-filtering vs. post-filtering"). Conversely, on single-investigation corpora (`< 50,000` chunks), exact cosine scan in `LocalVectorStore` executes with **100% deterministic recall** inside SQLite alongside strict `WHERE case_id = ?` SQL isolation.

## 2. Why Single-Mode Retrieval Fails OSINT Queries

- **Pure Dense Vector Search** blurs rare technical strings (`AS64512`, `198.51.100.42`, `EV-2026-004`, vessel IMO IDs) that carry little lexical frequency in general pretraining corpora.
- **Pure Sparse BM25 / FTS5 Search** misses paraphrases (`"beneficial owner"` vs `"ultimate controlling shareholder"`).

## 3. Reciprocal Rank Fusion (RRF) Mathematics

Raw BM25 scores (`[0, +inf)`) and cosine similarities (`[-1, 1]`) live on incompatible scales. **Reciprocal Rank Fusion (RRF)** eliminates arbitrary scalar calibration weights by combining rank positions directly:

$$\mathrm{RRF}(d) = \sum_{r \in \{\text{dense}, \text{lexical}\}} \frac{1}{k + \mathrm{rank}_r(d)}, \qquad k = 60$$

A chunk ranked `#2` densely (`1/62 = 0.0161`) and `#1` lexically (`1/61 = 0.0164`) accumulates `0.0325`, cleanly overtaking a chunk appearing only `#1` in one modality (`0.0164`).

## 4. Mandatory Case Isolation Invariant

`LocalVectorStore.search(...)` refuses empty `case_id` arguments and enforces `WHERE case_id = ?` before cosine scoring, eliminating accidental cross-investigation evidence contamination.

## 5. Authoritative References

1. Cormack, G. V., Clarke, C. L. A., & Buettcher, S. "Reciprocal Rank Fusion outperforms Condorcet and individual Rank Learning Methods." *SIGIR* 2009.
2. Malkov, Y. A., & Yashunin, D. A. "Efficient and robust approximate nearest neighbor search using Hierarchical Navigable Small World graphs" (HNSW). *IEEE TPAMI*, 2018. https://arxiv.org/abs/1603.00863 (Accessed 2026-12-18).
