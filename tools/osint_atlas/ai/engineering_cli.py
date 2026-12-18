"""CLI entry points for Module 19 AI Intelligence Engineering tools.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path

from osint_atlas.ai.agents import MultiAgentOrchestrator
from osint_atlas.ai.extraction import StructuredExtractor
from osint_atlas.ai.graphrag import AtlasGraphRAG
from osint_atlas.ai.ingestion import EvidenceIngestionPipeline
from osint_atlas.ai.mcp import AtlasMCPServer
from osint_atlas.ai.orchestration import EvidenceGroundedRAG
from osint_atlas.ai.retrieval import HybridRetriever, LocalVectorStore
from osint_atlas.ai.tools import IntelligenceToolRegistry
from osint_atlas.intel_db import IntelligenceDatabase


def main_rag(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="osint-ai-rag", description="Hybrid RAG query CLI")
    parser.add_argument("--db", type=Path, required=True, help="Path to Phase 6 SQLite DB")
    parser.add_argument("--case-id", required=True)
    parser.add_argument("--query", required=True)
    parser.add_argument("--top-k", type=int, default=5)
    args = parser.parse_args(list(argv) if argv is not None else None)

    db = IntelligenceDatabase(args.db)
    vs = LocalVectorStore(":memory:")
    EvidenceIngestionPipeline(vs).sync_from_intel_db(db, case_id=args.case_id)
    retriever = HybridRetriever(vs, db=db)
    res = EvidenceGroundedRAG(retriever).query(
        case_id=args.case_id, question=args.query, top_k=args.top_k
    )
    print(
        json.dumps(
            {
                "case_id": res.case_id,
                "execution_mode": res.execution_mode,
                "abstained": res.abstained,
                "cited_evidence_ids": list(res.cited_evidence_ids),
                "answer": res.answer,
            },
            indent=2,
        )
    )
    return 0


def main_graphrag(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="osint-ai-graphrag", description="GraphRAG query CLI")
    parser.add_argument("--db", type=Path, required=True)
    parser.add_argument("--case-id", required=True)
    parser.add_argument("--query", required=True)
    parser.add_argument("--hops", type=int, default=2)
    args = parser.parse_args(list(argv) if argv is not None else None)

    db = IntelligenceDatabase(args.db)
    vs = LocalVectorStore(":memory:")
    EvidenceIngestionPipeline(vs).sync_from_intel_db(db, case_id=args.case_id)
    retriever = HybridRetriever(vs, db=db)
    ctx = AtlasGraphRAG(db, retriever=retriever).query_context(
        case_id=args.case_id, query=args.query, max_hops=args.hops
    )
    print(
        json.dumps(
            {
                "case_id": ctx.case_id,
                "seed_entities": ctx.seed_entities,
                "observed_edges_count": len(ctx.observed_edges),
                "candidate_edges_count": len(ctx.candidate_edges),
                "communities": ctx.connected_communities,
            },
            indent=2,
        )
    )
    return 0


def main_extract(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="osint-ai-extract", description="Structured extractor CLI"
    )
    parser.add_argument("--evidence-id", required=True)
    parser.add_argument("--input-file", type=Path, required=True)
    args = parser.parse_args(list(argv) if argv is not None else None)

    text = args.input_file.read_text(encoding="utf-8")
    res = StructuredExtractor().extract(evidence_id=args.evidence_id, text=text)
    print(json.dumps(res.to_dict(), indent=2))
    return 0


def main_mcp(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="osint-ai-mcp", description="ATLAS JSON-RPC 2.0 MCP Server"
    )
    parser.add_argument("--db", type=Path, required=True)
    parser.add_argument("--case-id", required=True)
    parser.add_argument("--audit-log", type=Path, default=None)
    args = parser.parse_args(list(argv) if argv is not None else None)

    db = IntelligenceDatabase(args.db)
    vs = LocalVectorStore(":memory:")
    EvidenceIngestionPipeline(vs).sync_from_intel_db(db, case_id=args.case_id)
    reg = IntelligenceToolRegistry(db, retriever=HybridRetriever(vs, db=db))
    srv = AtlasMCPServer(reg, active_case_id=args.case_id, audit_log_path=args.audit_log)
    return srv.serve_stdio()


def main_agents(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="osint-ai-agents", description="Bounded 8-Agent runner")
    parser.add_argument("--db", type=Path, required=True)
    parser.add_argument("--case-id", required=True)
    parser.add_argument("--query", required=True)
    args = parser.parse_args(list(argv) if argv is not None else None)

    db = IntelligenceDatabase(args.db)
    vs = LocalVectorStore(":memory:")
    EvidenceIngestionPipeline(vs).sync_from_intel_db(db, case_id=args.case_id)
    reg = IntelligenceToolRegistry(db, retriever=HybridRetriever(vs, db=db))
    res = MultiAgentOrchestrator(reg).run(case_id=args.case_id, query=args.query)
    print(
        json.dumps(
            {
                "run_id": res.run_id,
                "case_id": res.case_id,
                "terminated_reason": res.terminated_reason,
                "total_steps": res.total_steps,
                "critic_passed": res.critic_passed,
                "approval_status": res.approval_status,
                "cited_evidence_ids": list(res.cited_evidence_ids),
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main_extract())
