# Module 20 Glossary

- **Contamination (Data Leakage)**: Accidental presence of held-out evaluation tasks or test answers inside training or RAG retrieval corpora, inflating reported metrics falsely.
- **Excessive Agency (LLM06)**: Granting AI models unguarded filesystem, network, or write permissions where indirect prompt injection can trigger harmful actions.
- **Indirect Prompt Injection**: Malicious instructions planted inside external open-source documents collected during normal OSINT ingestion.
- **MITRE ATLAS**: Knowledge base of adversary tactics, techniques, and case studies targeting machine learning and AI systems (`atlas.mitre.org`).
- **RAG Poisoning**: Injecting fabricated or adversarial documents into an organization's retrieval corpus so downstream AI syntheses propagate false attributions or hidden commands.
- **Selective Abstention**: Measuring whether an intelligence model honestly returns `insufficient_evidence` instead of guessing on unanswerable queries.
- **Supply-Chain Weight Pinning**: Verifying exact SHA-256 digests and avoiding executable pickle checkpoints (`trust_remote_code=False`, `.safetensors`/`.gguf`).
