# Hardware Deployment Profiles (Profiles 1–5)

OSINT-ATLAS designs AI workflows so resource-constrained students can complete every curriculum lab locally without paid cloud APIs or high-end GPUs.

![Local Deployment Profiles](../assets/local-deployment-profiles.svg)

## Memory Sizing Formula

Total local inference RAM/VRAM required during a session equals:

$$\text{Memory} \approx \text{Weight Footprint} + \text{KV Cache} + \text{Runtime Activation Overhead}$$

Where KV cache per token scales roughly with:
$$2 \times n_{\text{layers}} \times n_{\text{kv\_heads}} \times d_{\text{head}} \times \text{bytes\_per\_element} \times \text{context\_length}$$

Grouped-Query Attention (GQA) reduces $n_{\text{kv\_heads}}$, shrinking KV cache significantly compared to full multi-head attention.

## Profile Matrix

| Profile | Hardware Spec | Recommended Runtime | Model Class / Quantization | Context Window Target | OSINT-ATLAS Capabilities |
| --- | --- | --- | --- | --- | --- |
| **Profile 1** | 4–8 GB RAM, CPU-only | `.venv` Pure Python + Optional `llama.cpp` / `Ollama` | Deterministic Mock + `DeterministicHashEmbedder` + optional 1B–3B `Q4_K_M` GGUF | 2,048–4,096 | All Module 18–20 labs, Hybrid FTS5+Vector RAG, GraphRAG, MCP, 8-Agent harness |
| **Profile 2** | 16 GB RAM, CPU-only | `Ollama` or `llama.cpp` CPU (`-t` threads) | 7B–8B `Q4_K_M` GGUF (~4.5 GB weights) | 4,096–8,192 | Interactive local synthesis + local CPU neural embeddings |
| **Profile 3** | 32 GB RAM + 8 GB VRAM GPU | `Ollama` / `llama.cpp` CUDA/Vulkan partial or full offload | 7B–8B `Q4_K_M` or `Q5_K_M` full GPU offload | 8,192–16,384 | Fast iterative multi-turn extraction and local batch benchmarks |
| **Profile 4** | Apple Silicon (16–64 GB Unified Memory) | `Ollama` / `llama.cpp` Metal | 8B–14B+ `Q4_K_M`/`Q6_K` in unified memory | 8,192–32,768 | Multi-agent workflows and medium-weight structured extraction |
| **Profile 5** | Optional Remote Server | Self-hosted `vLLM` / remote `Ollama` over TLS | Organizational team cluster | Case-dependent | Disabled by default (`allow_remote=False`). Requires explicit URL allowlist + data classification clearance |

## Operational Guardrails

1. **Never fabricate latency or throughput**: Tokens/sec varies heavily by memory bandwidth, CPU AVX2/AVX-512 support, thermal throttling, and prompt size. Measure locally before sizing production jobs.
2. **Confidentiality Rule for Profile 5**: Sensitive investigative cases with unredacted witness details or active case drafts MUST stay on Profiles 1–4 unless explicit governance sign-off approves encrypted remote endpoints.
3. **Zero `trust_remote_code=True` by default**: Untrusted model repositories on public hubs must never auto-execute arbitrary Python modeling scripts.
