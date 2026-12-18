"""GraphRAG engine combining Phase 6 IntelligenceDatabase graphs & vector retrieval.

Strictly distinguishes `observed` edges stored in `relationships` from
`ai_inferred_candidate` edges proposed by AI extractors, requiring explicit
human approval before any candidate edge is promoted into verified case graphs.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import uuid
from collections import deque
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any

from osint_atlas.ai.retrieval.hybrid_retriever import HybridRetriever, RetrievedEvidence
from osint_atlas.intel_db import IntelligenceDatabase
from osint_atlas.phase7_contracts import DeterministicWorkbenchAdapter


@dataclass(frozen=True)
class GraphCandidateEdge:
    """Staged AI-inferred relationship edge awaiting human verification."""

    candidate_id: str
    case_id: str
    source_name: str
    relation: str
    target_name: str
    evidence_id: str
    edge_origin: str
    status: str


@dataclass(frozen=True)
class GraphRAGContext:
    """Combined graph neighborhood, candidate warning flags, and supporting chunks."""

    case_id: str
    seed_entities: list[str]
    observed_edges: list[dict[str, Any]]
    candidate_edges: list[GraphCandidateEdge]
    connected_communities: list[list[str]]
    retrieved_chunks: list[RetrievedEvidence]
    summary_markdown: str


class AtlasGraphRAG:
    """Provenance-preserving local/global GraphRAG engine atop Phase 6 SQLite DB."""

    def __init__(
        self,
        db: IntelligenceDatabase,
        retriever: HybridRetriever | None = None,
    ) -> None:
        self.db = db
        self.adapter = DeterministicWorkbenchAdapter(db)
        self.retriever = retriever
        self._init_candidate_table()

    def _init_candidate_table(self) -> None:
        with self.db.connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS ai_candidate_edges (
                    candidate_id TEXT PRIMARY KEY,
                    case_id TEXT NOT NULL REFERENCES cases(case_id) ON DELETE CASCADE,
                    source_name TEXT NOT NULL,
                    relation TEXT NOT NULL,
                    target_name TEXT NOT NULL,
                    evidence_id TEXT NOT NULL,
                    edge_origin TEXT NOT NULL DEFAULT 'ai_inferred_candidate',
                    status TEXT NOT NULL DEFAULT 'pending_review',
                    reviewer TEXT NOT NULL DEFAULT '',
                    created_utc TEXT NOT NULL
                )
                """
            )
            conn.commit()

    def stage_candidate_edge(
        self,
        *,
        case_id: str,
        source_name: str,
        relation: str,
        target_name: str,
        evidence_id: str,
    ) -> GraphCandidateEdge:
        """Stage an AI-proposed edge without mutating verified `relationships` table."""
        cit = self.adapter.validate_citations(case_id, [evidence_id])
        if not cit["valid"]:
            raise ValueError(
                f"Cannot stage candidate edge without valid case evidence_id: {evidence_id}"
            )

        cid = f"CAND-{uuid.uuid4().hex[:10].upper()}"
        now = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
        with self.db.connect() as conn:
            conn.execute(
                """
                INSERT INTO ai_candidate_edges (
                    candidate_id, case_id, source_name, relation, target_name,
                    evidence_id, edge_origin, status, reviewer, created_utc
                ) VALUES (?, ?, ?, ?, ?, ?, 'ai_inferred_candidate', 'pending_review', '', ?)
                """,
                (cid, case_id, source_name, relation, target_name, evidence_id, now),
            )
            self.db.log_audit(
                conn,
                case_id=case_id,
                actor="ai_graphrag",
                action="CANDIDATE_EDGE_STAGED",
                details={"candidate_id": cid, "source": source_name, "target": target_name},
            )
            conn.commit()

        return GraphCandidateEdge(
            candidate_id=cid,
            case_id=case_id,
            source_name=source_name,
            relation=relation,
            target_name=target_name,
            evidence_id=evidence_id,
            edge_origin="ai_inferred_candidate",
            status="pending_review",
        )

    def approve_candidate_edge(
        self,
        candidate_id: str,
        *,
        reviewer: str,
        source_entity_id: str,
        target_entity_id: str,
    ) -> dict[str, Any]:
        """Promote an approved candidate edge into verified `relationships` with human sign-off."""
        if not reviewer.strip():
            raise ValueError("Human reviewer identifier required to promote candidate edge.")
        with self.db.connect() as conn:
            row = conn.execute(
                "SELECT * FROM ai_candidate_edges WHERE candidate_id = ?", (candidate_id,)
            ).fetchone()
            if not row:
                raise ValueError(f"Unknown candidate_id '{candidate_id}'")
            rel_id = f"REL-AI-{candidate_id[-6:]}"
            conn.execute(
                """
                INSERT OR REPLACE INTO relationships (
                    rel_id, case_id, source_entity_id, target_entity_id,
                    rel_type, evidence_id, confidence
                ) VALUES (?, ?, ?, ?, ?, ?, 'analyst_verified')
                """,
                (
                    rel_id,
                    str(row["case_id"]),
                    source_entity_id,
                    target_entity_id,
                    str(row["relation"]),
                    str(row["evidence_id"]),
                ),
            )
            conn.execute(
                "UPDATE ai_candidate_edges SET status = 'approved', reviewer = ? "
                "WHERE candidate_id = ?",
                (reviewer, candidate_id),
            )
            self.db.log_audit(
                conn,
                case_id=str(row["case_id"]),
                actor=reviewer,
                action="CANDIDATE_EDGE_APPROVED",
                details={"candidate_id": candidate_id, "rel_id": rel_id},
            )
            conn.commit()
        return {"candidate_id": candidate_id, "rel_id": rel_id, "approved_by": reviewer}

    def list_candidate_edges(self, case_id: str) -> list[GraphCandidateEdge]:
        with self.db.connect() as conn:
            rows = conn.execute(
                "SELECT * FROM ai_candidate_edges WHERE case_id = ? ORDER BY created_utc",
                (case_id,),
            ).fetchall()
        return [
            GraphCandidateEdge(
                candidate_id=str(r["candidate_id"]),
                case_id=str(r["case_id"]),
                source_name=str(r["source_name"]),
                relation=str(r["relation"]),
                target_name=str(r["target_name"]),
                evidence_id=str(r["evidence_id"]),
                edge_origin=str(r["edge_origin"]),
                status=str(r["status"]),
            )
            for r in rows
        ]

    def query_context(
        self,
        *,
        case_id: str,
        query: str,
        max_hops: int = 2,
        top_k_chunks: int = 5,
    ) -> GraphRAGContext:
        """Retrieve bounded multi-hop graph neighborhood + hybrid evidence chunks."""
        entities = self.adapter.list_entities(case_id)
        id_to_name = {str(e["entity_id"]): str(e["canonical_name"]) for e in entities}
        observed = self.adapter.list_relationships(case_id)

        lower_q = query.lower()
        seed_ids = [
            str(e["entity_id"])
            for e in entities
            if any(
                tok in str(e["canonical_name"]).lower() for tok in lower_q.split() if len(tok) >= 3
            )
        ]
        if not seed_ids and entities:
            seed_ids = [str(entities[0]["entity_id"])]

        adj: dict[str, set[str]] = {}
        for rel in observed:
            u = str(rel["source_entity_id"])
            v = str(rel["target_entity_id"])
            adj.setdefault(u, set()).add(v)
            adj.setdefault(v, set()).add(u)

        reachable = self._bfs_bounded(adj, seed_ids, max_hops=max(1, min(max_hops, 3)))
        filtered_edges = [
            {
                **r,
                "edge_origin": "observed_db",
                "source_name": id_to_name.get(
                    str(r["source_entity_id"]), str(r["source_entity_id"])
                ),
                "target_name": id_to_name.get(
                    str(r["target_entity_id"]), str(r["target_entity_id"])
                ),
            }
            for r in observed
            if str(r["source_entity_id"]) in reachable or str(r["target_entity_id"]) in reachable
        ]
        communities = self._connected_components(id_to_name, adj)
        chunks = (
            self.retriever.retrieve(query, case_id=case_id, top_k=top_k_chunks)
            if self.retriever is not None
            else []
        )
        cands = self.list_candidate_edges(case_id)

        lines = [
            f"GraphRAG Context ({case_id}): {len(filtered_edges)} observed edges, "
            f"{len(cands)} unapproved AI candidate edges, {len(chunks)} chunks retrieved."
        ]
        return GraphRAGContext(
            case_id=case_id,
            seed_entities=[id_to_name.get(sid, sid) for sid in seed_ids],
            observed_edges=filtered_edges,
            candidate_edges=cands,
            connected_communities=communities,
            retrieved_chunks=chunks,
            summary_markdown="\n".join(lines),
        )

    @staticmethod
    def _bfs_bounded(adj: dict[str, set[str]], seeds: list[str], *, max_hops: int) -> set[str]:
        visited: set[str] = set(seeds)
        q: deque[tuple[str, int]] = deque((s, 0) for s in seeds)
        while q:
            node, depth = q.popleft()
            if depth >= max_hops:
                continue
            for nxt in adj.get(node, ()):
                if nxt not in visited:
                    visited.add(nxt)
                    q.append((nxt, depth + 1))
        return visited

    @staticmethod
    def _connected_components(
        id_to_name: dict[str, str], adj: dict[str, set[str]]
    ) -> list[list[str]]:
        visited: set[str] = set()
        comps: list[list[str]] = []
        for nid in sorted(id_to_name):
            if nid in visited:
                continue
            comp: list[str] = []
            q: deque[str] = deque([nid])
            visited.add(nid)
            while q:
                cur = q.popleft()
                comp.append(id_to_name.get(cur, cur))
                for nxt in sorted(adj.get(cur, ())):
                    if nxt not in visited:
                        visited.add(nxt)
                        q.append(nxt)
            comps.append(comp)
        return comps
