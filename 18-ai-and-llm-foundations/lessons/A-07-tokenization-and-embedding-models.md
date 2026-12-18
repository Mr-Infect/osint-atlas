# Lesson A-07: Tokenization and Embedding Models

**Module**: `18-ai-and-llm-foundations` | **Track**: Advanced Supplementary Specialization (`SUPP-AI-A`)  
**Code Implementation**: [`SimpleBPETokenizer`](../../tools/osint_atlas/ai/embeddings/tokenizer.py) & [`DeterministicHashEmbedder`](../../tools/osint_atlas/ai/embeddings/embedder.py)

![Prompt Context Window Token Budget](../assets/bpe-tokenization-budget.svg)

## 1. Why Subword Tokenization Exists

Splitting text strictly by whitespace leaves millions of rare domains, IPv6 addresses, SHA-256 digests, and multilingual names out-of-vocabulary (`<unk>`), while splitting byte-by-byte inflates sequence lengths by 4x–6x and triggers quadratic self-attention bottlenecks. **Subword tokenization**—specifically **Byte-Pair Encoding (BPE)**, **WordPiece**, and **SentencePiece**—learns an intermediate vocabulary ($32\text{k}$–$150\text{k}$ tokens) that keeps common words intact while cleanly decomposing rare OSINT identifiers into lossless byte/character subwords.

### How Byte-Pair Encoding Trains Iteratively

1. Initialize every word as character symbols terminated by end-of-word boundary (`</w>` or leading `Ġ`).
2. Count every adjacent symbol pair $(a, b)$ weighted by word frequency across the training corpus.
3. Merge the highest-frequency pair $(a, b) \to ab$ into the vocabulary and record the ordered merge rule.
4. Repeat up to target vocabulary size.

Crucial consequence for OSINT engineers: strings that are rare in web pretraining corpora—such as `198.51.100.42`, Base64 blobs, SHA-256 hex digests, and Cyrillic/Arabic legal entities—consume **2x to 4x more tokens per character** than common English prose! Always calculate budgets empirically rather than assuming a uniform 4-chars-per-token rule across non-Latin scripts or hex logs.

## 2. Token Budgets & Truncation Hazards

For any inference pass, total tokens MUST satisfy:
$$T_{\text{system}} + T_{\text{instruction}} + T_{\text{evidence}} + T_{\text{reserved\_output}} \le \text{context\_window}$$

When unbudgeted scraped pages push total tokens past the model's context ceiling, silent truncation cuts off either the earliest instructions (destroying security rules) or the latest retrieved chunks (dropping contradiction evidence), or causes malformed half-closed JSON outputs. Use `estimate_context_budget()` before every inference call.

## 3. Dense vs. Sparse Representations & Why Similarity != Agreement

- **Sparse Vectors (BM25 / TF-IDF)**: Exact high-dimensional lexical coordinates (`198.51.100.42`, `EV-2026-009`). Unmatched precision for exact technical indicators and proper nouns.
- **Dense Embeddings ($\mathbb{R}^d$, e.g., $d=384..1024$)**: Compressed semantic coordinates projecting topically related phrases close together under unit-normalized cosine similarity.

### Critical Trap: Semantically Similar, Factually Contradictory

Consider two synthetic OSINT excerpts tested in `LAB-AI-03`:
- Chunk A: `"Nordhaven Logistics confirmed joint ownership with Pelagic Shipping in 2025."`
- Chunk B: `"Nordhaven Logistics denied joint ownership with Pelagic Shipping in 2025."`

Because 9 out of 10 content words match identically, both embedding models and n-gram hash vectors place Chunk A and Chunk B at cosine similarity `> 0.85`. Therefore:
1. High cosine similarity guarantees **topical overlap**, never **corroboration** or **factual truth**.
2. Retrieval systems must surface contradicting neighbors so downstream analysis (ACH / Contradiction Validator) detects the dispute rather than blindly quoting the top rank!

## 4. Hands-On CLI Verification (`Local processing`)

```bash
# Local processing: Budget estimation across two evidence blocks
.venv/bin/python -m osint_atlas.ai.foundations_cli budget \
  --context-window 4096 \
  --instruction "Extract corporate entities as JSON." \
  --evidence "EV-01: Meridian Freight Ltd incorporated 2024." \
  --evidence "EV-02: Meridian Freight denied subsidiary status."
```

## 5. Authoritative References

1. Sennrich, R., Haddow, B., & Birch, A. "Neural Machine Translation of Rare Words with Subword Units" (BPE). ACL 2016. https://arxiv.org/abs/1508.07909 (Accessed 2026-12-18).
2. Reimers, N., & Gurevych, I. "Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks." EMNLP 2019. https://arxiv.org/abs/1908.10084 (Accessed 2026-12-18).
