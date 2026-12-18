# Lesson B-08: Function Calling and the 12 Typed Intelligence Tools

**Module**: `19-ai-intelligence-engineering` | **Track**: Advanced Supplementary Specialization (`SUPP-AI-B`)  
**Code Implementation**: [`IntelligenceToolRegistry`](../../tools/osint_atlas/ai/tools/registry.py)

## 1. Why Arbitrary Shell Access Is Unacceptable for OSINT Agents

Giving an LLM agent unrestricted `bash` or `curl` execution invites catastrophic failure: indirect prompt injection embedded inside a scraped page can steal local `.gnupg` keys, corrupt evidence manifests, query unauthorized private hosts (SSRF), or probe external targets outside investigative scope. OSINT-ATLAS replaces open shell execution with **12 strictly typed, case-scoped analytical tools** enforced deterministically inside `IntelligenceToolRegistry`.

## 2. The Complete 12-Tool Intelligence Surface

| # | Tool Name | Purpose | Mode | Approval Gate |
| --- | --- | --- | --- | --- |
| 1 | `search_evidence` | SQLite FTS5 keyword search | Read-only | Auto |
| 2 | `retrieve_evidence` | Hybrid dense + BM25 RRF retrieval | Read-only | Auto |
| 3 | `verify_evidence_integrity` | Verify CAS SHA-256 digest & byte size | Read-only | Auto |
| 4 | `query_entities` | List case-scoped canonical entities | Read-only | Auto |
| 5 | `query_relationships` | Query observed & candidate GraphRAG edges | Read-only | Auto |
| 6 | `query_timeline` | Return UTC chronological timeline events | Read-only | Auto |
| 7 | `extract_indicators` | Schema-checked IOC/entity extraction | Read-only | Auto |
| 8 | `retrieve_source_metadata` | Inspect Admiralty source grade & origin | Read-only | Auto |
| 9 | `evaluate_source_records` | Detect circular reporting via root origin ID | Read-only | Auto |
| 10 | `build_hypothesis_matrix` | Stage structured ACH scaffold for PIR | Read-only | Auto |
| 11 | `validate_citations` | Confirm cited `EV-*` exist inside active case | Read-only | Auto |
| 12 | `generate_report_draft` | Stage TLP-tagged intelligence draft | Mutating/Draft | **Requires `analyst_approved=True`** |

## 3. Mandatory Enforcement Invariants

Every `call_tool(...)` invocation checks three invariants before executing handler code:
1. Tool name must exist cleanly inside registered `_specs`.
2. Any explicit `case_id` argument MUST equal `active_case_id`—blocking cross-case probing immediately.
3. Any non-read-only tool (`requires_approval=True`) returns `blocked_pending_approval` unless explicit human sign-off (`analyst_approved=True`) is supplied!

## 4. Authoritative References

1. Schick, T. et al. "Toolformer: Language Models Can Teach Themselves to Use Tools." *NeurIPS* 2023. https://arxiv.org/abs/2302.04761 (Accessed 2026-12-18).
2. OWASP Top 10 for LLM Applications (`LLM06: Excessive Agency`). https://genai.owasp.org/llm-top-10/ (Accessed 2026-12-18).
