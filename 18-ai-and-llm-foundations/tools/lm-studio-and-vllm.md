# Tool Guide: LM Studio and vLLM

- **LM Studio**: Proprietary desktop GUI (https://lmstudio.ai/, accessed `2026-12-18`) built on GGUF/MLX backends offering a user-friendly local UI and OpenAI-compatible localhost server (`127.0.0.1:1234`). Suitable as an optional desktop interface; note closed-source licensing limits auditability in high-assurance labs.
- **vLLM**: High-throughput Apache 2.0 serving engine (https://docs.vllm.ai/, accessed `2026-12-18`) using PagedAttention for GPU batches (Profile 3/5). Requires dedicated GPU hardware and is unnecessary overhead for single-investigator Profile 1–2 workflows.

## Recommended Choice

- Students on 4–16 GB RAM: Start with pure-Python `OSINT-ATLAS` utilities + CLI `llama.cpp` or `Ollama`.
- Multi-analyst shared GPU workstations (Profile 5): Consider `vLLM` over TLS inside an isolated internal network.
