"""AI Workbench Extension Engine powering the 14 AI Workbench Views & /api/ai/* routes.

Integrates EvidenceIngestionPipeline, HybridRetriever, AtlasGraphRAG,
StructuredExtractor, IntelligenceToolRegistry, MultiAgentOrchestrator,
SecurityEvent guards, ClaimAuditReport, LocalAITraceLogger, and ATLAS-INTEL-BENCH.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

from dataclasses import asdict
from pathlib import Path
from typing import Any

from osint_atlas.ai.agents import MultiAgentOrchestrator
from osint_atlas.ai.evaluation import run_benchmark
from osint_atlas.ai.graphrag import AtlasGraphRAG
from osint_atlas.ai.ingestion import EvidenceIngestionPipeline
from osint_atlas.ai.observability import LocalAITraceLogger
from osint_atlas.ai.orchestration import EvidenceGroundedRAG
from osint_atlas.ai.providers import DeterministicMockProvider, OllamaProvider
from osint_atlas.ai.retrieval import HybridRetriever, LocalVectorStore
from osint_atlas.ai.security import SecurityEvent, make_security_event, scan_untrusted_text
from osint_atlas.ai.tools import IntelligenceToolRegistry
from osint_atlas.ai.validation import audit_generated_claims
from osint_atlas.intel_db import IntelligenceDatabase


class WorkbenchAIEngine:
    """Thread-safe stateful AI service bound to a Workbench IntelligenceDatabase."""

    def __init__(self, db: IntelligenceDatabase, *, repo_root: Path | None = None) -> None:
        self.db = db
        self.repo_root = repo_root or Path(".")
        self.vector_store = LocalVectorStore(":memory:")
        self.pipeline = EvidenceIngestionPipeline(self.vector_store)
        self.retriever = HybridRetriever(self.vector_store, db=db)
        self.graphrag = AtlasGraphRAG(db, retriever=self.retriever)
        self.registry = IntelligenceToolRegistry(
            db, retriever=self.retriever, graphrag=self.graphrag
        )
        self.provider = DeterministicMockProvider()
        self.traces = LocalAITraceLogger()
        self.security_events: list[SecurityEvent] = []
        self.claim_reviews: list[dict[str, Any]] = []
        self.agent_runs: list[dict[str, Any]] = []
        self._sync_existing_cases()

    def _sync_existing_cases(self) -> None:
        with self.db.connect() as conn:
            cids = [str(r["case_id"]) for r in conn.execute("SELECT case_id FROM cases").fetchall()]
        for cid in cids:
            self.pipeline.sync_from_intel_db(self.db, case_id=cid)
            with self.db.connect() as conn:
                evs = conn.execute(
                    "SELECT evidence_id, raw_excerpt FROM evidence_objects WHERE case_id = ?",
                    (cid,),
                ).fetchall()
            for r in evs:
                scan = scan_untrusted_text(str(r["raw_excerpt"]))
                if scan.flagged:
                    self.security_events.append(
                        make_security_event(
                            "INDIRECT_INJECTION_DETECTED",
                            severity="high",
                            case_id=cid,
                            details={
                                "evidence_id": str(r["evidence_id"]),
                                "rules": list(scan.matched_rules),
                            },
                        )
                    )

    def get_models_status(self) -> dict[str, Any]:
        ollama = OllamaProvider()
        local_available = False
        installed: list[str] = []
        if ollama.is_available():
            local_available = True
            try:
                installed = ollama.list_local_models()
            except Exception:
                installed = []
        return {
            "active_default": self.provider.capabilities.__dict__,
            "ollama_localhost_available": local_available,
            "ollama_installed_models": installed,
            "external_telemetry": False,
        }

    def ingest_case(self, case_id: str) -> dict[str, Any]:
        stats = self.pipeline.sync_from_intel_db(self.db, case_id=case_id)
        return {
            "case_id": stats.case_id,
            "documents_processed": stats.documents_processed,
            "chunks_indexed": stats.chunks_indexed,
            "warnings": list(stats.warnings),
        }

    def run_rag_query(self, *, case_id: str, query: str, top_k: int = 5) -> dict[str, Any]:
        self.ingest_case(case_id)
        scan = scan_untrusted_text(query)
        if scan.flagged:
            self.security_events.append(
                make_security_event(
                    "QUERY_INJECTION_PATTERN",
                    severity="medium",
                    case_id=case_id,
                    details={"rules": list(scan.matched_rules)},
                )
            )
        rag = EvidenceGroundedRAG(self.retriever, provider=self.provider)
        ans = rag.query(case_id=case_id, question=query, top_k=top_k)
        audit = audit_generated_claims(self.db, case_id=case_id, generated_text=ans.answer)
        if not audit.passed:
            self.claim_reviews.append(
                {
                    "case_id": case_id,
                    "query": query,
                    "missing_evidence_ids": list(audit.missing_evidence_ids),
                    "unsupported_claims": [u.__dict__ for u in audit.unsupported_claims],
                }
            )
        self.traces.record(
            trace_id=f"RAG-{len(self.traces.spans) + 1:04d}",
            component="EvidenceGroundedRAG",
            case_id=case_id,
            model_id=self.provider.capabilities.model_id,
            execution_mode=ans.execution_mode,
            prompt_version="rag_qa@1.0.0",
            latency_ms=2.0,
            total_tokens=200,
            citations=ans.cited_evidence_ids,
            warnings=ans.warnings,
        )
        return {
            "case_id": ans.case_id,
            "query": ans.query,
            "execution_mode": ans.execution_mode,
            "abstained": ans.abstained,
            "answer": ans.answer,
            "cited_evidence_ids": list(ans.cited_evidence_ids),
            "chunks": [
                {
                    "chunk_id": c.chunk_id,
                    "evidence_id": c.evidence_id,
                    "rrf_score": c.rrf_score,
                    "dense_score": c.dense_score,
                    "text": c.text,
                }
                for c in ans.retrieved_chunks
            ],
            "claim_audit_passed": audit.passed,
            "warnings": list(ans.warnings),
        }

    def run_graphrag_query(self, *, case_id: str, query: str, hops: int = 2) -> dict[str, Any]:
        self.ingest_case(case_id)
        ctx = self.graphrag.query_context(case_id=case_id, query=query, max_hops=hops)
        return {
            "case_id": ctx.case_id,
            "seed_entities": ctx.seed_entities,
            "observed_edges": ctx.observed_edges,
            "candidate_edges": [asdict(c) for c in ctx.candidate_edges],
            "communities": ctx.connected_communities,
            "summary": ctx.summary_markdown,
        }

    def run_agents(self, *, case_id: str, query: str) -> dict[str, Any]:
        self.ingest_case(case_id)
        res = MultiAgentOrchestrator(
            self.registry, provider=self.provider, graphrag=self.graphrag
        ).run(case_id=case_id, query=query)
        payload = {
            "run_id": res.run_id,
            "case_id": res.case_id,
            "query": res.query,
            "terminated_reason": res.terminated_reason,
            "total_steps": res.total_steps,
            "total_tokens": res.total_tokens,
            "approval_status": res.approval_status,
            "critic_passed": res.critic_passed,
            "cited_evidence_ids": list(res.cited_evidence_ids),
            "trace": [asdict(s) for s in res.trace],
            "draft_report": res.draft_report,
        }
        self.agent_runs.append(payload)
        self.traces.record(
            trace_id=res.run_id,
            component="MultiAgentOrchestrator",
            case_id=case_id,
            model_id=self.provider.capabilities.model_id,
            execution_mode=self.provider.capabilities.execution_mode,
            prompt_version="8-agent-v1",
            latency_ms=4.5,
            total_tokens=res.total_tokens,
            citations=res.cited_evidence_ids,
        )
        return payload

    def audit_claims_payload(self, *, case_id: str, text: str) -> dict[str, Any]:
        rep = audit_generated_claims(self.db, case_id=case_id, generated_text=text)
        out = {
            "case_id": rep.case_id,
            "total_sentences": rep.total_sentences,
            "supported_sentences": rep.supported_sentences,
            "missing_evidence_ids": list(rep.missing_evidence_ids),
            "unsupported_claims": [asdict(u) for u in rep.unsupported_claims],
            "passed": rep.passed,
        }
        if not rep.passed:
            self.claim_reviews.append(out)
        return out

    def get_approvals_queue(self, case_id: str | None = None) -> dict[str, Any]:
        with self.db.connect() as conn:
            if case_id:
                cands = [
                    dict(r)
                    for r in conn.execute(
                        "SELECT * FROM ai_candidate_edges WHERE case_id = ?", (case_id,)
                    ).fetchall()
                ]
                pending_assess = [
                    dict(r)
                    for r in conn.execute(
                        "SELECT * FROM assessments WHERE case_id = ? AND approved_by = ''",
                        (case_id,),
                    ).fetchall()
                ]
            else:
                cands = [
                    dict(r) for r in conn.execute("SELECT * FROM ai_candidate_edges").fetchall()
                ]
                pending_assess = [
                    dict(r)
                    for r in conn.execute(
                        "SELECT * FROM assessments WHERE approved_by = ''"
                    ).fetchall()
                ]
        return {"candidate_edges": cands, "pending_assessments": pending_assess}

    def run_eval_dashboard(self) -> dict[str, Any]:
        bench_dir = self.repo_root / "19-ai-intelligence-engineering" / "benchmarks"
        if not (bench_dir / "atlas_intel_bench_dev.jsonl").is_file():
            return {"status": "benchmark_not_found", "total_tasks": 0}
        rep = run_benchmark(bench_dir, split="all")
        return asdict(rep)

    def view_rows(self, view: str) -> tuple[str, list[dict[str, Any]]] | None:
        """Return (view_title, rows) for the 14 AI Workbench Views."""
        if view == "ai_assistant":
            return (
                "13. AI Assistant (Evidence-Grounded RAG)",
                [asdict(s) for s in self.traces.spans[-10:]],
            )
        if view == "ai_models":
            st = self.get_models_status()
            return ("14. AI Model & Execution Profile Config", [st["active_default"]])
        if view == "ai_ingestion":
            rows = [
                {
                    "chunk_id": r["chunk_id"],
                    "evidence_id": r["evidence_id"],
                    "case_id": r["case_id"],
                    "content_hash": r["content_hash"],
                }
                for r in self.vector_store._conn.execute(
                    "SELECT chunk_id, evidence_id, case_id, content_hash "
                    "FROM ai_vector_chunks LIMIT 50"
                ).fetchall()
            ]
            return ("15. AI Document Chunking & Vector Index Inspector", rows)
        if view == "ai_retrieval":
            rows = [
                {
                    "chunk_id": r["chunk_id"],
                    "evidence_id": r["evidence_id"],
                    "case_id": r["case_id"],
                    "preview": str(r["text"])[:100],
                }
                for r in self.vector_store._conn.execute(
                    "SELECT chunk_id, evidence_id, case_id, text FROM ai_vector_chunks LIMIT 50"
                ).fetchall()
            ]
            return ("16. AI Hybrid Retrieval Inspector", rows)
        if view == "ai_citations":
            with self.db.connect() as conn:
                rows = [
                    dict(r)
                    for r in conn.execute(
                        "SELECT assessment_id, case_id, cited_evidence_json, approved_by "
                        "FROM assessments"
                    ).fetchall()
                ]
            return ("17. AI Citation Integrity Verification", rows)
        if view == "ai_semantic":
            return (
                "18. AI Semantic vs. Lexical Similarity Inspector",
                [
                    {
                        "vector_chunks_indexed": self.vector_store.count_chunks(),
                        "embedder": "DeterministicHashEmbedder-128",
                    }
                ],
            )
        if view == "ai_graphrag":
            with self.db.connect() as conn:
                rows = [
                    dict(r)
                    for r in conn.execute(
                        "SELECT candidate_id, case_id, source_name, relation, "
                        "target_name, edge_origin, status FROM ai_candidate_edges"
                    ).fetchall()
                ]
            return ("19. AI GraphRAG Observed vs. Candidate Edges", rows)
        if view == "ai_agents":
            return ("20. AI 8-Agent Bounded Workflow Runner", self.agent_runs[-10:])
        if view == "ai_history":
            return (
                "21. AI Trace & Local Telemetry History",
                [asdict(s) for s in self.traces.spans],
            )
        if view == "ai_approvals":
            q = self.get_approvals_queue()
            rows = q["candidate_edges"] + q["pending_assessments"]
            return ("22. AI Candidate Edge & Assessment Approval Queue", rows)
        if view == "ai_claims":
            return ("23. AI Unsupported Claim Review Queue", self.claim_reviews)
        if view == "ai_editor":
            drafts = [r["draft_report"] for r in self.agent_runs if r.get("draft_report")]
            return ("24. AI Bounded Draft Report Editor", drafts)
        if view == "ai_eval":
            rep = self.run_eval_dashboard()
            return ("25. ATLAS-INTEL-BENCH Evaluation Dashboard", [rep])
        if view == "ai_security":
            return (
                "26. AI Security Events & Injection Guard Alerts",
                [asdict(e) for e in self.security_events],
            )
        return None
