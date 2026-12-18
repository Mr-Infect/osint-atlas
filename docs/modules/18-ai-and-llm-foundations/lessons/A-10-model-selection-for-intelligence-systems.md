# Lesson A-10: Model Selection for Intelligence Systems

**Module**: `18-ai-and-llm-foundations` | **Track**: Advanced Supplementary Specialization (`SUPP-AI-A`)  
**Decision Matrix**: [Model Selection Decision Tree](../methodologies/model-selection-decision-tree.md)

## 1. Engineering Beyond Hype: Selecting the Minimal Adequate Tool

Responsible intelligence engineering matches task failure modes and hardware constraints (`Profiles 1–5`) rather than chasing frontier model branding.

| Intelligence Component | Preferred Architecture | Typical Parameter Scale | Why? |
| --- | --- | --- | --- |
| Technical Indicator Parser | Regex + RFC validators | 0 parameters | Exact, zero compute overhead, zero hallucination |
| Bulk Document Triage | TF-IDF / Linear Logistic / Small Encoder | 0–110M | Handles 100k docs on laptop CPU safely |
| Dense Retrieval Embeddings | Dedicated Bi-Encoder (e.g., BGE / Nomic / MiniLM) or Deterministic Hash Fallback | 22M–335M | Fast vector indexing calibrated specifically for cosine retrieval |
| Cross-Encoder Reranking | Cross-Encoder or Hybrid RRF Score Fusion | 22M–110M | Sharp precision improvement on top-30 candidates |
| Local Extraction & RAG Synthesis | Quantized Local Instruct LLM (`Q4_K_M`–`Q8_0`) or Deterministic Mock | 3B–14B | Structured JSON compliance, good 8K–32K evidence grounding |
| Sensitive Unredacted Case Data | Strictly Profiles 1–4 local execution (`Mock` / `Ollama` localhost) | Variable | Eliminates third-party telemetry & leak exposure |

## 2. Reproducibility & Licensing Verification Checklist

Before adopting any open-weight model family (`Qwen`, `Llama`, `Mistral`, `Gemma`, `Phi`, `BGE`):
1. Read its actual weight license file (Apache 2.0 / MIT vs. custom community clauses restricting commercial or domain uses).
2. Verify pinned SHA-256 checksums / digests and `.gguf` or `.safetensors` serialization.
3. Verify maximum effective context window empirically on synthetic needle-in-evidence tests rather than trusting marketing context banners.
4. Confirm deterministic behavior on `temperature=0.0` against schema checks before connecting the model to case pipelines.

## 3. Practical Exercise (`LAB-AI-04`)

Proceed to [LAB-AI-04](../labs/lab-ai-04-structured-prompting-and-local-inference/README.md) to benchmark structured JSON Schema extraction, abstention behavior on empty evidence, and indirect prompt injection resistance using `DeterministicMockProvider` (and optionally local `OllamaProvider` when present).

## 4. Authoritative References

1. National Institute of Standards and Technology (NIST). *Generative Artificial Intelligence Profile (NIST AI 600-1)*, July 2024. https://doi.org/10.6028/NIST.AI.600-1 (Accessed 2026-12-18).
2. MITRE Corporation. *ATLAS — Adversarial Threat Landscape for Artificial-Intelligence Systems*. https://atlas.mitre.org/ (Accessed 2026-12-18).
