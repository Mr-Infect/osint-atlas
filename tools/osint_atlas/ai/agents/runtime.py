"""Bounded 8-Agent state-machine runtime ending at human analyst approval.

Roles:
1. PlannerAgent -> validates active PIRs and bounds investigation scope
2. CollectionAgent -> verifies collected evidence hashes & inventory
3. RetrievalAgent -> runs hybrid dense+FTS5 RRF search
4. ExtractionAgent -> runs schema-checked IOC & entity extraction
5. GraphAgent -> queries GraphRAG neighborhood + candidate edge separation
6. AnalysisAgent -> checks source independence & contradiction hypotheses
7. CriticAgent -> audits every claim for EV-* citations & missing provenance
8. ReportDraftingAgent -> produces bounded draft marked pending human review

Enforces hard `max_steps`, `max_tokens`, cycle detection, and termination gates.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import uuid
from dataclasses import dataclass, field
from typing import Any, Literal

from osint_atlas.ai.graphrag.graph_rag import AtlasGraphRAG
from osint_atlas.ai.providers.base import ChatMessage, InferenceProvider
from osint_atlas.ai.providers.mock_provider import DeterministicMockProvider
from osint_atlas.ai.tools.registry import IntelligenceToolRegistry

AgentRole = Literal[
    "PlannerAgent",
    "CollectionAgent",
    "RetrievalAgent",
    "ExtractionAgent",
    "GraphAgent",
    "AnalysisAgent",
    "CriticAgent",
    "ReportDraftingAgent",
]

PIPELINE_ORDER: tuple[AgentRole, ...] = (
    "PlannerAgent",
    "CollectionAgent",
    "RetrievalAgent",
    "ExtractionAgent",
    "GraphAgent",
    "AnalysisAgent",
    "CriticAgent",
    "ReportDraftingAgent",
)


@dataclass(frozen=True)
class AgentTraceStep:
    """Single audited step inside a multi-agent run."""

    step_number: int
    role: AgentRole
    action: str
    tokens_used: int
    status: str
    cited_evidence_ids: tuple[str, ...]
    summary: str


@dataclass(frozen=True)
class AgentRunResult:
    """Complete audited output of one bounded 8-agent workflow."""

    run_id: str
    case_id: str
    query: str
    terminated_reason: str
    total_steps: int
    total_tokens: int
    approval_status: str
    critic_passed: bool
    cited_evidence_ids: tuple[str, ...]
    trace: tuple[AgentTraceStep, ...]
    draft_report: dict[str, Any] = field(default_factory=dict)


class MultiAgentOrchestrator:
    """Deterministic bounded state machine orchestrating 8 intelligence agents."""

    def __init__(
        self,
        registry: IntelligenceToolRegistry,
        *,
        provider: InferenceProvider | None = None,
        graphrag: AtlasGraphRAG | None = None,
        max_steps: int = 8,
        max_tokens: int = 12000,
    ) -> None:
        self.registry = registry
        self.provider: InferenceProvider = provider or DeterministicMockProvider()
        self.graphrag = graphrag or registry.graphrag
        self.max_steps = max(1, min(max_steps, 16))
        self.max_tokens = max(500, max_tokens)

    def run(
        self,
        *,
        case_id: str,
        query: str,
        analyst_approved_draft: bool = False,
    ) -> AgentRunResult:
        """Execute bounded 8-agent investigation state machine scoped strictly to `case_id`."""
        run_id = f"RUN-{uuid.uuid4().hex[:8].upper()}"
        trace: list[AgentTraceStep] = []
        total_tokens = 0
        cited_evs: list[str] = []
        retrieved_chunks: list[dict[str, Any]] = []
        seen_signatures: set[str] = set()
        terminated_reason = "completed_pending_human_approval"
        critic_passed = False
        draft_report: dict[str, Any] = {}

        for idx, role in enumerate(PIPELINE_ORDER, start=1):
            if idx > self.max_steps:
                terminated_reason = "halted_max_steps_reached"
                break
            if total_tokens >= self.max_tokens:
                terminated_reason = "halted_max_token_budget"
                break

            sig = f"{role}:{case_id}:{query[:40]}"
            if sig in seen_signatures:
                terminated_reason = "halted_duplicate_loop_detected"
                break
            seen_signatures.add(sig)

            step_tokens = 80
            status = "ok"
            summary = ""
            step_cites: list[str] = []

            if role == "PlannerAgent":
                ach = self.registry.call_tool(
                    "build_hypothesis_matrix",
                    {"question": query},
                    active_case_id=case_id,
                )
                step_cites = list(ach.data.get("available_evidence_ids", []))[:5]
                summary = f"Scoped PIR query with {len(step_cites)} candidate EV items."
            elif role == "CollectionAgent":
                if step_cites or cited_evs:
                    ev_to_check = (step_cites or cited_evs)[0]
                    res = self.registry.call_tool(
                        "verify_evidence_integrity",
                        {"evidence_id": ev_to_check},
                        active_case_id=case_id,
                    )
                    summary = f"Verified CAS digest record for {ev_to_check} (ok={res.ok})."
                    if res.ok:
                        step_cites = [ev_to_check]
                else:
                    summary = "No evidence_ids staged yet; continuing to retrieval."
            elif role == "RetrievalAgent":
                res = self.registry.call_tool(
                    "retrieve_evidence",
                    {"query": query, "top_k": 5},
                    active_case_id=case_id,
                )
                retrieved_chunks = list(res.data.get("chunks", []))
                step_cites = sorted(
                    {
                        str(c.get("evidence_id", ""))
                        for c in retrieved_chunks
                        if c.get("evidence_id")
                    }
                )
                cited_evs = sorted(set(cited_evs) | set(step_cites))
                summary = (
                    f"Retrieved {len(retrieved_chunks)} chunks across "
                    f"{len(step_cites)} EV artifacts."
                )
            elif role == "ExtractionAgent":
                if cited_evs:
                    ext = self.registry.call_tool(
                        "extract_indicators",
                        {"evidence_id": cited_evs[0]},
                        active_case_id=case_id,
                    )
                    summary = (
                        f"Extracted {len(ext.data.get('entities', []))} entities, "
                        f"{len(ext.data.get('indicators', []))} IOCs."
                    )
                    step_cites = [cited_evs[0]]
                else:
                    summary = "Skipped extraction: zero retrieved evidence."
            elif role == "GraphAgent":
                g_res = self.registry.call_tool(
                    "query_relationships",
                    {"query": query},
                    active_case_id=case_id,
                )
                summary = (
                    f"Inspected {len(g_res.data.get('observed_edges', []))} observed edges and "
                    f"{len(g_res.data.get('candidate_edges', []))} pending candidate edges."
                )
            elif role == "AnalysisAgent":
                eval_src = self.registry.call_tool(
                    "evaluate_source_records", {}, active_case_id=case_id
                )
                msgs = [
                    ChatMessage(role="system", content="Assess evidence consistency strictly."),
                    ChatMessage(
                        role="user",
                        content=f"Query: {query}\nEvidence IDs: {', '.join(cited_evs) or 'NONE'}",
                    ),
                ]
                resp = self.provider.generate(msgs, temperature=0.0, max_tokens=256)
                step_tokens = resp.total_tokens
                warns = len(eval_src.data.get("circular_dependency_warnings", {}))
                summary = (
                    f"Synthesized grounded assessment ({resp.execution_mode}); "
                    f"{warns} circular origin warnings."
                )
                step_cites = list(cited_evs)
            elif role == "CriticAgent":
                val = self.registry.call_tool(
                    "validate_citations",
                    {"evidence_ids": cited_evs},
                    active_case_id=case_id,
                )
                critic_passed = bool(val.data.get("valid", False))
                status = "passed" if critic_passed else "flagged_missing_citations"
                step_cites = list(cited_evs)
                summary = f"Citation integrity audit valid={critic_passed}."
            elif role == "ReportDraftingAgent":
                if not critic_passed:
                    status = "abstained_insufficient_citations"
                    draft_report = {
                        "case_id": case_id,
                        "status": "insufficient_evidence",
                        "requires_human_approval": True,
                        "cited_evidence_ids": cited_evs,
                    }
                    summary = (
                        "Critic blocked ungrounded synthesis; emitted insufficient_evidence draft."
                    )
                else:
                    rep = self.registry.call_tool(
                        "generate_report_draft",
                        {"tlp": "TLP:GREEN"},
                        active_case_id=case_id,
                        analyst_approved=analyst_approved_draft,
                    )
                    draft_report = {
                        "case_id": case_id,
                        "status": "pending_human_approval" if not rep.ok else "staged_draft",
                        "requires_human_approval": True,
                        "cited_evidence_ids": cited_evs,
                        "payload": rep.data,
                    }
                    summary = "Staged report draft awaiting explicit human sign-off."

            total_tokens += step_tokens
            trace.append(
                AgentTraceStep(
                    step_number=idx,
                    role=role,
                    action=role.replace("Agent", "").lower(),
                    tokens_used=step_tokens,
                    status=status,
                    cited_evidence_ids=tuple(step_cites),
                    summary=summary,
                )
            )

        return AgentRunResult(
            run_id=run_id,
            case_id=case_id,
            query=query,
            terminated_reason=terminated_reason,
            total_steps=len(trace),
            total_tokens=total_tokens,
            approval_status="approved"
            if analyst_approved_draft and critic_passed
            else "pending_human_approval",
            critic_passed=critic_passed,
            cited_evidence_ids=tuple(cited_evs),
            trace=tuple(trace),
            draft_report=draft_report,
        )
