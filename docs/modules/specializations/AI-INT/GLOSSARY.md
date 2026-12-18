# AI-INT Technical Glossary

- **Reciprocal Rank Fusion**: Rank-position summation combining incompatible sparse BM25 and dense cosine retrieval scores.
- **Selective Abstention**: Explicit refusal (`insufficient_evidence`) when case evidence does not establish the answer.
- **Candidate Edge Quarantine**: Storing LLM-proposed triples separately from verified `relationships` until human review.
- **Prompt-Injection Defense-in-Depth**: Combining delimiter escaping, read-only tools, case locks, and claim verification.
