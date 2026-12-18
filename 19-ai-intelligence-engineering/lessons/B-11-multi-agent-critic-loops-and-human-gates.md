# Lesson B-11: Multi-Agent Critic Loops and Human Approval Gates

**Module**: `19-ai-intelligence-engineering` | **Track**: Advanced Supplementary Specialization (`SUPP-AI-B`)  
**Code Implementation**: [`MultiAgentOrchestrator`](../../tools/osint_atlas/ai/agents/runtime.py) & [`AnalystApprovalGate`](../../tools/osint_atlas/phase7_contracts.py)

## 1. Defense Against Compounding Multi-Agent Hallucinations

In naive multi-agent pipelines, downstream drafting agents assume upstream extraction or graph agents produced ground truth—compounding one subtle date error into an authoritative-looking intelligence assessment. Inserting an explicit **adversarial `CriticAgent`** before any draft generation catches three critical defects automatically:
- Uncited assertions missing valid `EV-*` evidence keys (`validate_citations`).
- Conflated `ai_inferred_candidate` graph edges masquerading as verified ownership facts.
- Circular dependencies where three seemingly distinct blogs quote the exact same `root_origin_id`.

## 2. Mandatory Human-in-the-Loop Governance (`AnalystApprovalGate`)

Notice how `MultiAgentOrchestrator` handles `ReportDraftingAgent`:
- If `CriticAgent` sets `critic_passed=False`, the pipeline forces an `abstained_insufficient_citations` status and refuses to draft claims.
- Even when `CriticAgent` passes, `approval_status` remains `"pending_human_approval"` unless an authenticated human reviewer inspects citations and invokes `approve_assessment(...)` / `approve_candidate_edge(...)` explicitly!

**Non-Negotiable Accountability Rule**: Autonomous software agents NEVER own intelligence conclusions or trigger external communications independently.

## 3. Authoritative References

1. Berkeley Protocol on Digital Open Source Investigations (Human accountability & reproducibility principles).
2. OWASP Top 10 for LLM Applications (`LLM06: Excessive Agency` & `LLM09: Misinformation`).
