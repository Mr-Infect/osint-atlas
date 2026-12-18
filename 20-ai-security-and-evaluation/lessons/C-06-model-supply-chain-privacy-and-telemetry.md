# Lesson C-06: Model Supply Chain, Privacy Protection & Local Telemetry

**Module**: `20-ai-security-and-evaluation` | **Code**: [`LocalAITraceLogger`](../../tools/osint_atlas/ai/observability/telemetry.py)

![Local AI Observability Pipeline](../assets/security-observability-pipeline.svg)

## 1. Supply-Chain Risks in Open-Weight Ecosystems

Public weight hubs occasionally host typosquatted repositories containing malicious `pickle` deserializers, backdoored `modeling_*.py` hooks executed via `trust_remote_code=True`, or restrictive hidden license terms. Always apply [Governance Policy 02](../methodologies/model-approval-and-supply-chain-policy.md): use `.gguf` or `.safetensors`, `trust_remote_code=False`, and cryptographic hash verification (`osint-hash`).

## 2. Privacy & Observability Without Silent Exfiltration

Third-party AI observability SaaS wrappers routinely ship full prompt evidence snippets, case entity names, and bearer tokens off the investigator's machine by default. `LocalAITraceLogger` enforces:
- `external_telemetry = False` permanently in local code paths.
- Regex redaction (`SECRET_REDACT_RE`) scrubbing accidental API keys or `Bearer` credentials before writing local audit JSONL spans.
- Strict separation between unredacted local casework (`Profiles 1–4`) and explicit governance-cleared endpoints (`Profile 5`).

## 3. Authoritative References

1. NIST AI Risk Management Framework (`Privacy-Enhanced` & `Govern` functions). https://doi.org/10.6028/NIST.AI.100-1 (Accessed 2026-12-18).
