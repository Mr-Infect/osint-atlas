# Tool Guide: Ollama

- **Purpose**: Local model runner exposing a localhost HTTP API (`/api/chat`, `/api/generate`, `/api/embeddings`, `/api/tags`) around `llama.cpp` GGUF backends.
- **Official Documentation**: https://github.com/ollama/ollama (MIT License, accessed `2026-12-18`).
- **Role in OSINT-ATLAS**: Optional local inference and embedding engine (`OllamaProvider` and `OllamaEmbedder`) for Profiles 1–4.

## Architecture & Security Posture

Ollama runs a background daemon (`ollama serve`) defaulting to `127.0.0.1:11434`. Keeping it bound strictly to loopback prevents unauthorized LAN peers from querying sensitive investigation prompts or enumerating locally loaded models.

## Essential Commands

```bash
# Read-only: Inspect locally installed models without network pull
ollama list

# Read-only: Query local tags endpoint via curl
curl -s http://127.0.0.1:11434/api/tags | jq .

# Local processing: Inspect model manifest, template, and quantization details
ollama show qwen3:8b
```

## Integration in OSINT-ATLAS

`tools/osint_atlas/ai/providers/ollama_provider.py` refuses any non-localhost endpoint unless `allow_remote=True` is explicitly provided, uses bounded HTTP timeouts (`30s` default), and never auto-downloads models in automated scripts.

## Limitations

- Higher idle memory/service abstraction compared to raw `llama-cli`.
- Does not natively enforce retrieval grounding or citation validation—those MUST be implemented by your RAG pipeline (`osint-ai-rag`).
