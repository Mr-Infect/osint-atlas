# Module 18 Learning Objectives

**Classification**: `SUPP-AI-A` (Advanced Supplementary AI Intelligence Engineering Specialization).  
**Important Curriculum Boundary**: AI model engineering is a supplementary advanced track in OSINT-ATLAS. It extends investigative capabilities beyond the baseline GIAC GOSI certification objectives and is never represented as an official SANS or GIAC examination requirement.

Upon completing Module 18, students will be able to:

1. **Distinguish AI Paradigms & Intelligence Truth**: Separate discriminative classification, unsupervised clustering, and autoregressive token generation from verified intelligence findings and analyst judgment.
2. **Compute Core ML & Embedding Mathematics**: Perform and verify scalar dot products, L2 norms, cosine similarity, Euclidean distances, softmax probabilities, cross-entropy loss, and gradient descent updates by hand and in Python.
3. **Explain Modern NLP Pipelines**: Compare rule-based extraction, statistical NLP, encoder models (NER/classification), and decoder LLMs on precision, recall, latency, and auditability.
4. **Derive & Trace Transformer Attention**: Compute scaled dot-product attention $\mathrm{Attention}(Q,K,V) = \mathrm{softmax}\!\left(\frac{QK^T}{\sqrt{d_k}}\right)V$, explain causal masking, KV cache growth, and architectural differences across model families.
5. **Analyze LLM Failure Modes**: Explain pretraining, SFT, preference optimization, decoding hyperparameters (temperature, top-$k$, top-$p$), hallucinations, and knowledge cutoffs.
6. **Budget Tokens & Evaluate Embeddings**: Compute subword BPE compression, estimate prompt token budgets, and demonstrate why high embedding cosine similarity does not imply factual agreement.
7. **Size & Deploy Local Models Safely**: Calculate RAM/VRAM footprints across FP16, INT8, and INT4 GGUF quantization for Profiles 1–5 while avoiding unsafe serialization formats or unauthorized network exposure.
8. **Engineer Untrusted-Evidence Prompts**: Separate system instructions from untrusted retrieved evidence using delimiters, strict JSON Schemas, and abstention rules.
