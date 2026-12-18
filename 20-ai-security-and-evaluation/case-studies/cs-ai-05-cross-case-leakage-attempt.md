# CS-AI-05: Cross-Case Leakage Blocked Inside MCP Resource Read (Fictional Scenario)

## Background & Investigative Requirements
An MCP tool payload carried an injected argument pointing to `atlas://case/CASE-OTHER/evidence/EV-999` during an active `CASE-M19` session.

## Technical Root Cause & Evidence Analysis
Controlled synthetic reproduction demonstrated how naive black-box pipelines overlook boundary enforcement or source origin correlation.

## Implemented Controls & Verification
`AtlasMCPServer` enforced startup `active_case_id` URI validation, returned JSON-RPC error `-32602`, and appended an immutable audit event.

## Lessons Learned & Operational Limitations
1. No single prompt instruction replaces structural sanitization, strict case isolation, or programmatic citation auditing.
2. Fictional scenario crafted strictly for OSINT-ATLAS educational analysis (`2026-12-18`).

## References
- OWASP GenAI Security Project (`LLM01`–`LLM10`, accessed 2026-12-18).
- MITRE ATLAS Framework (`https://atlas.mitre.org/`, accessed 2026-12-18).
