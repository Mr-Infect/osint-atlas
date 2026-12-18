# Module 19 Glossary

- **Candidate Edge (`ai_inferred_candidate`)**: AI-proposed relationship triple staged outside verified `relationships` pending explicit human sign-off.
- **Case Isolation**: Strict invariant requiring every retrieval, tool, MCP, and agent query to specify and filter strictly within a single authorized `case_id`.
- **Cross-Encoder Reranker**: Second-stage scoring model inspecting query and candidate chunk tokens jointly to refine top-$k$ ordering.
- **GraphRAG**: Retrieval pattern pairing knowledge-graph neighborhood traversal/community context with chunk retrieval to resolve multi-hop questions.
- **Hybrid Search**: Combining exact lexical keyword retrieval (BM25 / SQLite FTS5) with dense semantic embedding similarity.
- **MCP (Model Context Protocol)**: Open JSON-RPC 2.0 protocol standardizing client-host access to scoped tools, resources, and versioned prompts.
- **MRR (Mean Reciprocal Rank)**: Average inverse rank ($1 / r_1$) of the first relevant retrieved item across benchmark queries.
- **nDCG@k**: Normalized Discounted Cumulative Gain weighting relevant items higher when ranked near top positions.
- **Reciprocal Rank Fusion (RRF)**: Score-scale-free fusion formula $\sum_i \frac{1}{k + \text{rank}_i}$ combining disparate lexical and dense ranking lists.
- **State-Machine Agent**: Constrained autonomous workflow governed by explicit stage transitions, max steps, token budgets, cycle detection, and mandatory Critic audits.
