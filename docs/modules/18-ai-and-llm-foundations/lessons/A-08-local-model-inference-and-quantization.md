# Lesson A-08: Local Model Inference and Quantization Engineering

**Module**: `18-ai-and-llm-foundations` | **Track**: Advanced Supplementary Specialization (`SUPP-AI-A`)  
**Companion Guide**: [Hardware Deployment Profiles (Profiles 1–5)](../methodologies/hardware-deployment-profiles.md)

![Quantization Memory Tradeoffs](../assets/quantization-memory-tradeoffs.svg)

## 1. Model Formats & Supply-Chain Safety

Deploying local AI models on an investigative workstation introduces weight-format security boundaries:
- **`.safetensors`**: Standardized header + raw byte offsets; zero executable code during weight loading. Recommended for PyTorch/Transformers pipelines.
- **`.gguf`**: Unified single-file format (`llama.cpp` / `Ollama`) packaging quantized tensors alongside vocabulary and chat templates without Python `pickle`.
- **`.pt` / `.bin` (`pickle`)**: Legacy serialized Python objects capable of arbitrary code execution unless loaded strictly with `weights_only=True` from verified hashes. Avoid on operational OSINT hosts.

## 2. Numerical Precision & Quantization Trade-Offs

Uncompressed FP32 weights require `4 bytes/parameter`, pricing a modest 7-billion-parameter model at `~28 GB` before adding any KV cache. Quantization shrinks per-weight bit width:

- **FP16 / BF16 (`2 bytes`)**: ~14 GB for 7B weights; lossless practical reference precision.
- **INT8 / `Q8_0` (`1 byte`)**: ~7.5–8.0 GB; near-zero perplexity loss, double memory bandwidth efficiency.
- **INT4 / `Q4_K_M` (`~0.55 bytes avg`)**: ~4.3–4.8 GB for 7B weights using k-quant mixed bit allocation (preserving sensitive attention/output layers at slightly higher bit precision). **Sweet spot for 8–16 GB RAM CPU/laptop workflows.**

*Warning on extreme 2-bit quantization (`Q2_K`)*: Severe precision collapse disproportionately damages exact JSON brace closure, entity spelling, and negative reasoning ("did NOT sanction"). Keep intelligence extraction at `Q4_K_M` or higher whenever hardware permits.

## 3. Bandwidth Bottleneck, KV Cache & Throughput Metrics

Autoregressive text generation is **memory-bandwidth bound**, not FLOP bound: generating each token reads every active model parameter from RAM or VRAM.
- **Time to First Token (TTFT)**: Compute-heavy prompt prefill stage processing all prompt + retrieved evidence tokens in parallel.
- **Decode Throughput (tokens/sec)**: Memory-bandwidth-bound sequential generation stage.
- **Hardware Profiles**: Documented in detail in [methodologies/hardware-deployment-profiles.md](../methodologies/hardware-deployment-profiles.md) covering Profiles 1–5 (`4–8 GB CPU`, `16 GB CPU`, `32 GB + 8 GB GPU`, `Apple Silicon Unified Memory`, and `Explicit Remote Server`).

*Verified Host Observation (`2026-12-18`)*: On this workstation `/usr/local/bin/ollama` is installed with local GGUF models listed via `ollama list` (`mistral:latest`, `qwen3:8b`), while OSINT-ATLAS unit tests and deterministic verification default cleanly to `DeterministicMockProvider` so zero GPU or daemon dependency breaks offline checks.

## 4. Authoritative References

1. Dettmers, T. et al. "The case for 4-bit precision: k-bit Inference Scaling Laws." *ICML* 2023. https://arxiv.org/abs/2212.09720 (Accessed 2026-12-18).
2. `llama.cpp` GGUF Format Specification. https://github.com/ggml-org/ggml/blob/master/docs/gguf.md (Accessed 2026-12-18).
3. Ollama Model Runner Documentation. https://github.com/ollama/ollama (Accessed 2026-12-18).
