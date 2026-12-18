# Lesson B-10: Agentic OSINT and Bounded State Machines

**Module**: `19-ai-intelligence-engineering` | **Track**: Advanced Supplementary Specialization (`SUPP-AI-B`)  
**Code Implementation**: [`MultiAgentOrchestrator`](../../tools/osint_atlas/ai/agents/runtime.py)

![Bounded 8-Agent State Machine](../assets/eight-agent-state-machine.svg)

## 1. Why Unbounded "AutoGPT" Loops Fail Intelligence Work

Unconstrained ReAct loops ("think -> act -> observe -> forever") exhibit fatal investigative flaws: runaway token budgets, repetitive tool loops on ambiguous queries, drifting away from initial PIRs, and silent invention of facts when steps compound errors ($p^n$). OSINT-ATLAS replaces unconstrained open loops with a **deterministic bounded finite-state machine** across **8 specialized roles**.

## 2. The 8 Specialized Agent Roles

1. **`PlannerAgent`**: Reads PIRs & available evidence inventory via `build_hypothesis_matrix`.
2. **`CollectionAgent`**: Audits SHA-256 checksums & integrity records via `verify_evidence_integrity`.
3. **`RetrievalAgent`**: Executes hybrid dense+FTS5 RRF search via `retrieve_evidence`.
4. **`ExtractionAgent`**: Extracts structured entities, IOCs, dates, and candidate edges via `extract_indicators`.
5. **`GraphAgent`**: Traverses verified graph neighborhoods and flags quarantined candidate edges via `query_relationships`.
6. **`AnalysisAgent`**: Audits source independence (`evaluate_source_records` circular-reporting check) and synthesizes assessment via model provider (`T=0.0`).
7. **`CriticAgent`**: Programmatically audits every cited `EV-*` identifier via `validate_citations`.
8. **`ReportDraftingAgent`**: Produces either `insufficient_evidence` (if Critic failed) or a staged draft strictly marked `pending_human_approval`.

## 3. Hard Runtime Termination Guards

- `max_steps` ceiling (default `8`, cap `16`) guarantees predictable step completion.
- `max_tokens` ceiling (`12000` default) prevents runaway inference bills or OOM pressure.
- `seen_signatures` loop detection halts repetitive state cycles cleanly (`halted_duplicate_loop_detected`).

## 4. Authoritative References

1. Yao, S. et al. "ReAct: Synergizing Reasoning and Acting in Language Models." *ICLR* 2023. https://arxiv.org/abs/2210.03629 (Accessed 2026-12-18).
2. NIST AI RMF 1.0 (`Manage` function for operational AI risk monitoring).
