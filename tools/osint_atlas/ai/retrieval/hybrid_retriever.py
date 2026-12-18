"""Hybrid lexical (BM25/FTS5) + dense vector retrieval with Reciprocal Rank Fusion.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import json
import math
import re
from collections import Counter
from dataclasses import dataclass
from typing import Any

from osint_atlas.ai.embeddings.embedder import DeterministicHashEmbedder, EmbeddingProvider
from osint_atlas.ai.retrieval.vector_store import LocalVectorStore
from osint_atlas.intel_db import IntelligenceDatabase

TOKEN_RE = re.compile(r"[a-z0-9_.:/-]{2,}")


@dataclass(frozen=True)
class RetrievedEvidence:
    """Fused retrieval candidate carrying provenance and component scores."""

    chunk_id: str
    evidence_id: str
    parent_doc_id: str
    case_id: str
    text: str
    dense_score: float
    lexical_score: float
    rrf_score: float
    metadata: dict[str, Any]


class HybridRetriever:
    """Combines SQLite vector similarity with BM25/FTS5 lexical matching via RRF."""

    def __init__(
        self,
        vector_store: LocalVectorStore,
        *,
        embedder: EmbeddingProvider | None = None,
        db: IntelligenceDatabase | None = None,
        rrf_k: int = 60,
    ) -> None:
        self.vector_store = vector_store
        self.embedder: EmbeddingProvider = embedder or DeterministicHashEmbedder()
        self.db = db
        self.rrf_k = max(1, rrf_k)

    def retrieve(
        self,
        query: str,
        *,
        case_id: str,
        top_k: int = 5,
        source_filter: str | None = None,
        candidate_pool: int = 25,
    ) -> list[RetrievedEvidence]:
        """Run dense + lexical search scoped to `case_id` and fuse via RRF."""
        if not case_id.strip():
            raise ValueError("case_id must be non-empty")
        q_vec = self.embedder.embed(query)
        dense_hits = self.vector_store.search(
            q_vec, case_id=case_id, top_k=candidate_pool, source_filter=source_filter
        )

        lexical_hits = self._bm25_scan(
            query, case_id=case_id, top_k=candidate_pool, source_filter=source_filter
        )
        if self.db is not None:
            try:
                fts_docs = self.db.search_fts(query, case_id=case_id, limit=candidate_pool)
            except Exception:
                fts_docs = []
            for rank_doc in fts_docs:
                ev_id = str(rank_doc.get("evidence_id", ""))
                for hit in dense_hits:
                    if hit.evidence_id == ev_id:
                        lexical_hits[hit.chunk_id] = max(lexical_hits.get(hit.chunk_id, 0.0), 1.0)

        dense_rank = {h.chunk_id: idx + 1 for idx, h in enumerate(dense_hits)}
        dense_map = {h.chunk_id: h for h in dense_hits}
        lex_ordered = sorted(lexical_hits.items(), key=lambda kv: (-kv[1], kv[0]))
        lex_rank = {cid: idx + 1 for idx, (cid, _) in enumerate(lex_ordered)}

        fused: list[RetrievedEvidence] = []
        all_ids = set(dense_map.keys()) | {cid for cid, _ in lex_ordered}
        for cid in all_ids:
            dense_hit = dense_map.get(cid)
            if dense_hit is None:
                continue
            rrf = 0.0
            if cid in dense_rank:
                rrf += 1.0 / (self.rrf_k + dense_rank[cid])
            if cid in lex_rank:
                rrf += 1.0 / (self.rrf_k + lex_rank[cid])
            fused.append(
                RetrievedEvidence(
                    chunk_id=cid,
                    evidence_id=dense_hit.evidence_id,
                    parent_doc_id=dense_hit.parent_doc_id,
                    case_id=dense_hit.case_id,
                    text=dense_hit.text,
                    dense_score=dense_hit.score,
                    lexical_score=round(lexical_hits.get(cid, 0.0), 6),
                    rrf_score=round(rrf, 6),
                    metadata=dense_hit.metadata,
                )
            )
        fused.sort(key=lambda r: (-r.rrf_score, -r.dense_score, r.chunk_id))
        return fused[: max(1, top_k)]

    def _bm25_scan(
        self,
        query: str,
        *,
        case_id: str,
        top_k: int,
        source_filter: str | None,
    ) -> dict[str, float]:
        rows = self.vector_store._conn.execute(
            "SELECT chunk_id, text, metadata_json FROM ai_vector_chunks WHERE case_id = ?",
            (case_id,),
        ).fetchall()
        q_tokens = TOKEN_RE.findall(query.lower())
        if not q_tokens or not rows:
            return {}

        docs: list[tuple[str, Counter[str], int]] = []
        df: Counter[str] = Counter()
        for r in rows:
            if (
                source_filter
                and json.loads(str(r["metadata_json"])).get("source_id") != source_filter
            ):
                continue
            toks = TOKEN_RE.findall(str(r["text"]).lower())
            tf = Counter(toks)
            for term in set(toks):
                df[term] += 1
            docs.append((str(r["chunk_id"]), tf, len(toks)))

        if not docs:
            return {}
        n_docs = len(docs)
        avg_len = max(1.0, sum(dl for _, _, dl in docs) / n_docs)
        k1, b = 1.5, 0.75

        scores: dict[str, float] = {}
        for cid, tf, dl in docs:
            score = 0.0
            for qt in q_tokens:
                if qt not in tf:
                    continue
                idf = math.log(1.0 + (n_docs - df[qt] + 0.5) / (df[qt] + 0.5))
                freq = tf[qt]
                denom = freq + k1 * (1.0 - b + b * (dl / avg_len))
                score += idf * ((freq * (k1 + 1.0)) / max(1e-9, denom))
            if score > 0.0:
                scores[cid] = score
        top_items = sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))[:top_k]
        return dict(top_items)
