# Tool Guide: llama.cpp

- **Purpose**: Minimal-dependency C/C++ inference engine and GGUF ecosystem for CPU and GPU execution of quantized Transformer models.
- **Official Documentation**: https://github.com/ggml-org/llama.cpp (MIT License, accessed `2026-12-18`).

## Internal Architecture

1. Reads single-file `.gguf` archives containing tensor blocks, tokenizer vocabulary, BPE merges, and chat templates.
2. Uses memory-mapping (`mmap`) so weights page directly from OS page cache rather than duplicating large Python heaps.
3. Supports SIMD vectorization (AVX2/AVX-512 on x86, NEON on ARM) and optional Metal/CUDA/Vulkan layer offloading (`-ngl`).

## Important Flags & Grammar Constrained Decoding

```bash
# Local processing: Deterministic CPU run with explicit thread and context bounds
llama-cli -m /path/to/model-q4_k_m.gguf -c 4096 -t 4 --temp 0.0 -p "Summarize EV-001"

# Local processing: Start loopback OpenAI-compatible server
llama-server -m /path/to/model-q4_k_m.gguf --host 127.0.0.1 --port 8080 -c 4096
```

## Key Strength: GBNF Grammar Enforcement

`llama.cpp` supports GBNF grammars (`--grammar-file`) that mask invalid tokens directly on logits before sampling, guaranteeing syntactically valid JSON even on tiny 1B–3B Profile 1 models. **Note**: Syntactic JSON validity does NOT guarantee factual accuracy of extracted values!
