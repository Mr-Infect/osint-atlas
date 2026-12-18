# Governance Policy 04: AI Incident Response & Disclosure Template

## Trigger Conditions
- Suspected indirect prompt injection or RAG corpus poisoning altering draft conclusions.
- Cross-case data leakage (`case_id` boundary violation) or unexpected non-loopback inference call.
- Published assessment found to contain fabricated `EV-*` citations or unverified hallucinations.

## Immediate Containment Playbook
1. Freeze active `AtlasMCPServer` / `MultiAgentOrchestrator` jobs (`read_only_mode=True`).
2. Quarantine implicated `evidence_id` chunks and inspect `LocalAITraceLogger` spans + `audit_events`.
3. Re-run deterministic extraction without LLM synthesis (`osint-extract`) to isolate raw source strings.
4. Issue formal correction notice citing exact `assessment_id`, root cause, and re-verified primary `EV-*` artifacts.
