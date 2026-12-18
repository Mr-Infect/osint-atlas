# Module 18 Study Guide

## Recommended Sequence

1. **Mathematical & Algorithmic Core (`A-01` – `A-03`) + `LAB-AI-01`**: Master vectors, cosine similarity, softmax, and gradient descent before touching neural architectures.
2. **Linguistic & Architectural Core (`A-04` – `A-07`) + `LAB-AI-02`, `LAB-AI-03`**: Work through NLP errors, attention derivations, LLM decoding, BPE merges, and the contradiction similarity trap.
3. **Local Operations & Structured Prompting (`A-08` – `A-10`) + `LAB-AI-04`**: Configure hardware profiles, inspect safetensors vs pickle safety, and enforce JSON Schema extraction with untrusted-evidence boundaries.

## Key Pitfalls to Watch For

- Confusing **high cosine similarity** between two embeddings with **factual agreement** (`10% vs 90% revenue growth` share high lexical/semantic overlap while contradicting each other).
- Confusing **deterministic decoding (`temperature=0.0`)** with **factual truth**. Zero temperature picks the highest-probability next token consistently, including consistent hallucinations.
- Allowing retrieved text blobs from web pages or PDFs into the `system` prompt role rather than isolated evidence data blocks.
