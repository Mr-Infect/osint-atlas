# Tool Guide: Hugging Face Transformers

- **Purpose**: Python library providing model definitions, tokenizers, generation pipelines, and evaluation hooks for encoder and decoder models.
- **Official Documentation**: https://huggingface.co/docs/transformers (Apache 2.0 License, accessed `2026-12-18`).

## Safe OSINT Engineering Usage

1. Always verify `trust_remote_code=False` (default behavior) when loading third-party checkpoints so arbitrary `.py` modeling files from repositories never execute automatically.
2. Prefer `.safetensors` weights over `.bin` (`pickle`) archives (`use_safetensors=True`).
3. Pin specific Git commit hashes or SHA-256 digests (`revision="..."`) for reproducible intelligence pipelines.

## Comparison vs GGUF Runtimes

| Dimension | Transformers (PyTorch) | llama.cpp / Ollama (GGUF) |
| --- | --- | --- |
| Encoder / Classifier models | Best supported (BERT/RoBERTa/BGE) | Limited |
| Low-RAM CPU quantization | Requires extra bitsandbytes/ONNX steps | First-class native `Q4_K_M`/`Q8_0` |
| Python footprint | Heavy (`torch` + dependencies, multi-GB) | Lean C++ daemon or CLI |
