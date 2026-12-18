# Lesson B-04: Reranking and Retrieval Evaluation Metrics

**Module**: `19-ai-intelligence-engineering` | **Track**: Advanced Supplementary Specialization (`SUPP-AI-B`)  
**Code Implementation**: [`LexicalOverlapReranker` & `evaluate_retrieval`](../../tools/osint_atlas/ai/reranking/reranker.py)

## 1. Bi-Encoder Retrieval vs. Second-Stage Reranking

A dense **bi-encoder** embeds the query and each chunk independently so document vectors can be precomputed offline. Because query tokens never cross-attend directly with chunk tokens until final dot-product comparison, subtle negation or phrase order cues get compressed. A **second-stage reranker** inspects the top-20 to top-50 candidates jointly against the query to produce crisp top-5 precision without sacrificing index speed.

`LexicalOverlapReranker` combines base `rrf_score`, query unigram/bigram coverage, and a diversity penalty preventing duplicate chunks from a single noisy document from crowding out corroborating sources.

## 2. Quantitative Retrieval Evaluation Metrics

Evaluate retrieval pipelines rigorously before blaming LLM prompts for missed facts (`evaluate_retrieval()`):

- **$\text{Precision}@k$**: Fraction of top-$k$ retrieved items that are genuinely relevant: $\frac{|\text{Retrieved}_{1..k} \cap \text{Relevant}|}{k}$.
- **$\text{Recall}@k$**: Fraction of all relevant case items recovered within top-$k$: $\frac{|\text{Retrieved}_{1..k} \cap \text{Relevant}|}{|\text{Relevant}|}$.
- **Mean Reciprocal Rank ($\text{MRR}$)**: $\frac{1}{|Q|}\sum_{q \in Q} \frac{1}{\text{rank}_q}$ where $\text{rank}_q$ is the position of the *first* relevant hit.
- **Normalized Discounted Cumulative Gain ($\text{nDCG}@k$)**:
  $$\mathrm{DCG}@k = \sum_{i=1}^k \frac{rel_i}{\log_2(i + 1)}, \qquad \mathrm{nDCG}@k = \frac{\mathrm{DCG}@k}{\mathrm{IDCG}@k}$$

**Operational Rule**: If $\text{Recall}@5$ sits below `0.60`, prompt tuning CANNOT cure downstream misses—fix chunk boundaries, FTS5 tokenization, or hybrid fusion first!

## 3. Authoritative References

1. Järvelin, K., & Kekäläinen, J. "Cumulated gain-based evaluation of IR techniques." *ACM TOIS*, 20(4), 422–446, 2002.
2. Nogueira, R., & Cho, K. "Passage Re-ranking with BERT." 2019. https://arxiv.org/abs/1901.04085 (Accessed 2026-12-18).
