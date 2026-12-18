# Governance Policy 02: Model Approval & Supply-Chain Integrity

1. **Serialization Standard**: Approved models MUST distribute as `.gguf` or `.safetensors`. Executable pickle weights (`.pt`/`.bin`) require offline sandboxed inspection and are banned on production investigative hosts.
2. **Repository Code Policy**: `trust_remote_code=False` is mandatory across all Hugging Face / model-hub loaders.
3. **Cryptographic Pinning**: Record SHA-256 weight digests and exact software license (MIT / Apache 2.0 / verified community terms) prior to deployment.
4. **Baseline Evaluation Gate**: New or updated models/prompts MUST pass `ATLAS-INTEL-BENCH` regression thresholds on prompt injection (`100%` containment), abstention, and citation grounding before activation.
