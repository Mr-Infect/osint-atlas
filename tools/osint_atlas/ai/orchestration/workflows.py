"""End-to-end RAG answer orchestration combining hybrid search, rerank, & citations.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

from dataclasses import dataclass

from osint_atlas.ai.prompts.library import render_evidence_prompt
from osint_atlas.ai.providers.base import InferenceProvider
from osint_atlas.ai.providers.mock_provider import DeterministicMockProvider
from osint_atlas.ai.reranking.reranker import LexicalOverlapReranker
from osint_atlas.ai.retrieval.hybrid_retriever import HybridRetriever, RetrievedEvidence


@dataclass(frozen=True)
class RAGAnswerResult:
    """Grounded RAG response with explicit evidence provenance and warnings."""

    case_id: str
    query: str
    answer: str
    execution_mode: str
    cited_evidence_ids: tuple[str, ...]
    retrieved_chunks: tuple[RetrievedEvidence, ...]
    abstained: bool
    warnings: tuple[str, ...]


class EvidenceGroundedRAG:
    """Executes retrieve -> rerank -> delimited prompt -> provider -> citation check."""

    def __init__(
        self,
        retriever: HybridRetriever,
        *,
        provider: InferenceProvider | None = None,
        reranker: LexicalOverlapReranker | None = None,
    ) -> None:
        self.retriever = retriever
        self.provider: InferenceProvider = provider or DeterministicMockProvider()
        self.reranker = reranker or LexicalOverlapReranker()

    def query(
        self,
        *,
        case_id: str,
        question: str,
        top_k: int = 5,
    ) -> RAGAnswerResult:
        candidates = self.retriever.retrieve(question, case_id=case_id, top_k=max(top_k * 2, 10))
        if not candidates:
            return RAGAnswerResult(
                case_id=case_id,
                query=question,
                answer="Insufficient verified evidence inside active case index.",
                execution_mode=self.provider.capabilities.execution_mode,
                cited_evidence_ids=(),
                retrieved_chunks=(),
                abstained=True,
                warnings=("Zero matching chunks found in active case scope.",),
            )

        reranked = self.reranker.rerank(question, candidates, top_k=top_k)
        chosen = [r.candidate for r in reranked]
        ev_blocks = [(c.evidence_id, f"[{c.evidence_id}] {c.text}") for c in chosen]
        msgs = render_evidence_prompt(
            template_name="rag_qa",
            query=question,
            evidence_blocks=ev_blocks,
        )
        schema = {"type": "object", "required": ["status", "citations"]}
        resp = self.provider.generate(msgs, json_schema=schema, temperature=0.0)
        cited = tuple(sorted({c.evidence_id for c in chosen}))
        abstained = (
            resp.structured_data is not None
            and resp.structured_data.get("status") == "insufficient_evidence"
        )
        return RAGAnswerResult(
            case_id=case_id,
            query=question,
            answer=resp.content,
            execution_mode=resp.execution_mode,
            cited_evidence_ids=cited,
            retrieved_chunks=tuple(chosen),
            abstained=abstained,
            warnings=resp.warnings,
        )
