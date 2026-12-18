# Model Selection Decision Tree for Intelligence Engineering

Choosing the largest available generative LLM is often the slowest, costliest, and least auditable option for intelligence processing. Select the narrowest model class whose verification properties fit the analytical task.

```
Start: What is the intelligence task?
  |
  +-- Need exact match / deterministic regex / schema syntax?
  |     --> Use rules + parser (NO LLM). Zero hallucination risk.
  |
  +-- Need high-volume triage / spam / topic labeling across >10k docs?
  |     --> Use lightweight supervised classifier or encoder (Logistic / TF-IDF / Encoder).
  |
  +-- Need semantic similarity search or clustering?
  |     --> Use dedicated Embedding Model (cosine normalized) + SQLite FTS5 hybrid fusion.
  |
  +-- Need structured entity / indicator extraction from noisy prose?
  |     --> Small/Medium Local Instruct Model (7B-8B Q4/Q8) + JSON Schema validator + span check.
  |
  +-- Need synthesis across multiple retrieved EV-* chunks + GraphRAG + Critic review?
        --> Instruct Model with >=8K context + strict citation enforcement + Analyst Approval Gate.
```

## Five Selection Dimensions

1. **Determinism & Auditability**: Rules and supervised encoders produce repeatable scores; decoder LLMs sample over token probabilities and must be pinned to `temperature=0.0` plus schema constraints.
2. **Serialization & Execution Safety**: Prefer `.gguf` and `.safetensors` over `.pickle`/`.pt` weights from unknown sources.
3. **License Verification**: Verify model weights license (e.g., Apache 2.0, MIT, Llama Community License, Qwen License) before integrating into organizational workflows.
4. **Context vs Effective Attention Recall**: Published context windows (e.g., 128K) do not guarantee uniform attention across the middle of dense evidence dumps ("lost in the middle"). Chunk cleanly and retrieve top-$k$.
5. **Domain Sensitivity**: Never pass restricted investigative material to unvetted hosted endpoints.
