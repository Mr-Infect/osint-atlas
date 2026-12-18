# Module 18 Glossary

- **Autoregressive Generation**: Predicting one token sequentially conditioned on the prompt and all previously generated tokens.
- **Byte-Pair Encoding (BPE)**: Subword tokenization algorithm that iteratively merges the most frequent adjacent symbol pairs into a fixed vocabulary.
- **Causal Masking**: Setting future token attention logits ($j > i$) to $-\infty$ prior to softmax so decoder tokens cannot attend ahead.
- **Cosine Similarity**: Normalized dot product $\frac{a \cdot b}{\|a\|\|b\|} \in [-1, 1]$ measuring vector orientation independent of magnitude.
- **Context Window**: Maximum combined token capacity (system prompt + conversation + retrieved context + generated output) processed in a single forward pass.
- **GGUF**: Binary model file format used by `llama.cpp` and Ollama combining tensor weights and tokenizer metadata without arbitrary Python `pickle` execution.
- **Hallucination**: Fluent model generation containing claims, identifiers, citations, or facts unsupported by retrieved evidence or parametric knowledge.
- **KV Cache**: Runtime memory buffer storing previously computed Key and Value matrices for earlier tokens to avoid redundant $O(N^2)$ recomputation during autoregressive decoding.
- **Logits**: Unnormalized real-valued scores produced by the language model output projection prior to softmax conversion into token probabilities.
- **Quantization**: Mapping higher-precision floating-point weights (FP16/BF16) into lower-bit integer representations (INT8, INT4) to shrink memory bandwidth and RAM/VRAM footprint.
- **Safetensors**: Memory-mappable tensor serialization format designed to prevent arbitrary code execution vulnerabilities associated with Python `pickle` `.bin`/`.pt` checkpoints.
- **Self-Attention**: Mechanism computing contextualized token representations via weighted combinations of Value vectors derived from Query-Key compatibility.
- **Softmax**: Normalization function converting arbitrary logits $z_i$ into a valid probability distribution summing to $1.0$.
- **Top-$p$ (Nucleus) Sampling**: Restricting candidate next tokens to the smallest set whose cumulative probability mass meets threshold $p$.
