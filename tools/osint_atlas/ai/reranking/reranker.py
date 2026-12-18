"""Lightweight CPU reranker and IR metrics (Precision@k, Recall@k, MRR, nDCG).

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import math
import re
from collections.abc import Sequence
from dataclasses import dataclass

from osint_atlas.ai.retrieval.hybrid_retriever import RetrievedEvidence

TOKEN_RE = re.compile(r"[a-z0-9_.:/-]{2,}")


@dataclass(frozen=True)
class RerankedEvidence:
    """Retrieved evidence re-scored by phrase overlap and diversity signals."""

    candidate: RetrievedEvidence
    rerank_score: float


@dataclass(frozen=True)
class RetrievalMetrics:
    """Standard offline information-retrieval evaluation metrics."""

    precision_at_k: float
    recall_at_k: float
    mrr: float
    ndcg_at_k: float


class LexicalOverlapReranker:
    """Cross-score reranker emphasizing exact query bigram hits and novel evidence diversity."""

    def rerank(
        self,
        query: str,
        candidates: Sequence[RetrievedEvidence],
        *,
        top_k: int = 5,
    ) -> list[RerankedEvidence]:
        q_tokens = TOKEN_RE.findall(query.lower())
        q_set = set(q_tokens)
        q_bigrams = {f"{q_tokens[i]}_{q_tokens[i + 1]}" for i in range(len(q_tokens) - 1)}
        seen_evidence: set[str] = set()
        scored: list[RerankedEvidence] = []

        for cand in candidates:
            c_tokens = TOKEN_RE.findall(cand.text.lower())
            c_set = set(c_tokens)
            c_bigrams = {f"{c_tokens[i]}_{c_tokens[i + 1]}" for i in range(len(c_tokens) - 1)}
            unigram_cov = len(q_set & c_set) / max(1, len(q_set))
            bigram_cov = len(q_bigrams & c_bigrams) / max(1, len(q_bigrams)) if q_bigrams else 0.0
            base = (cand.rrf_score * 30.0) + (unigram_cov * 0.5) + (bigram_cov * 0.5)
            # Mild diversity nudge so repeated chunks from same EV-* don't monopolize top-k
            if cand.evidence_id in seen_evidence:
                base *= 0.85
            seen_evidence.add(cand.evidence_id)
            scored.append(RerankedEvidence(candidate=cand, rerank_score=round(base, 6)))

        scored.sort(key=lambda r: (-r.rerank_score, r.candidate.chunk_id))
        return scored[: max(1, top_k)]


def evaluate_retrieval(
    retrieved_ids: Sequence[str],
    relevant_ids: set[str],
    *,
    k: int = 5,
) -> RetrievalMetrics:
    """Compute Precision@k, Recall@k, MRR, and nDCG@k without external dependencies."""
    cutoff = list(retrieved_ids[: max(1, k)])
    hits = [1 if rid in relevant_ids else 0 for rid in cutoff]
    tp = sum(hits)
    precision = tp / len(cutoff) if cutoff else 0.0
    recall = tp / len(relevant_ids) if relevant_ids else 0.0

    mrr = 0.0
    for idx, flag in enumerate(hits, start=1):
        if flag:
            mrr = 1.0 / idx
            break

    dcg = sum(flag / math.log2(idx + 1) for idx, flag in enumerate(hits, start=1))
    ideal_hits = min(len(relevant_ids), len(cutoff))
    idcg = sum(1.0 / math.log2(idx + 1) for idx in range(1, ideal_hits + 1))
    ndcg = (dcg / idcg) if idcg > 0 else 0.0

    return RetrievalMetrics(
        precision_at_k=round(precision, 4),
        recall_at_k=round(recall, 4),
        mrr=round(mrr, 4),
        ndcg_at_k=round(ndcg, 4),
    )
