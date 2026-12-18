"""Persistent case-isolated vector store backed by SQLite JSON storage.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import json
import sqlite3
import threading
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from osint_atlas.ai.chunking.chunker import EvidenceChunk
from osint_atlas.ai.embeddings.math_ops import cosine_similarity


@dataclass(frozen=True)
class VectorHit:
    """Single dense vector retrieval match."""

    chunk_id: str
    evidence_id: str
    parent_doc_id: str
    case_id: str
    score: float
    text: str
    metadata: dict[str, Any]


class LocalVectorStore:
    """Zero-external-dependency SQLite-backed vector index with strict case isolation."""

    def __init__(self, db_path: Path | str = ":memory:") -> None:
        self._lock = threading.RLock()
        self._conn = sqlite3.connect(str(db_path), check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        self._init_schema()

    def _init_schema(self) -> None:
        self._conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS ai_vector_chunks (
                chunk_id TEXT PRIMARY KEY,
                parent_doc_id TEXT NOT NULL,
                evidence_id TEXT NOT NULL,
                case_id TEXT NOT NULL,
                chunk_index INTEGER NOT NULL,
                total_chunks INTEGER NOT NULL,
                text TEXT NOT NULL,
                content_hash TEXT NOT NULL,
                vector_json TEXT NOT NULL,
                metadata_json TEXT NOT NULL
            );
            CREATE INDEX IF NOT EXISTS idx_ai_vec_case ON ai_vector_chunks(case_id);
            CREATE INDEX IF NOT EXISTS idx_ai_vec_ev ON ai_vector_chunks(evidence_id);
            """
        )
        self._conn.commit()

    def close(self) -> None:
        self._conn.close()

    def upsert_chunk(self, chunk: EvidenceChunk, vector: list[float]) -> None:
        """Insert or update a chunk vector deterministically."""
        with self._lock:
            self._conn.execute(
                """
                INSERT INTO ai_vector_chunks (
                    chunk_id, parent_doc_id, evidence_id, case_id, chunk_index,
                    total_chunks, text, content_hash, vector_json, metadata_json
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(chunk_id) DO UPDATE SET
                    text=excluded.text,
                    content_hash=excluded.content_hash,
                    vector_json=excluded.vector_json,
                    metadata_json=excluded.metadata_json
                """,
                (
                    chunk.chunk_id,
                    chunk.parent_doc_id,
                    chunk.evidence_id,
                    chunk.case_id,
                    chunk.chunk_index,
                    chunk.total_chunks,
                    chunk.text,
                    chunk.content_hash,
                    json.dumps(vector),
                    json.dumps(chunk.metadata, sort_keys=True),
                ),
            )
            self._conn.commit()

    def count_chunks(self, case_id: str | None = None) -> int:
        with self._lock:
            if case_id:
                row = self._conn.execute(
                    "SELECT COUNT(*) AS cnt FROM ai_vector_chunks WHERE case_id = ?", (case_id,)
                ).fetchone()
            else:
                row = self._conn.execute("SELECT COUNT(*) AS cnt FROM ai_vector_chunks").fetchone()
            return int(row["cnt"]) if row else 0

    def search(
        self,
        query_vector: list[float],
        *,
        case_id: str,
        top_k: int = 5,
        source_filter: str | None = None,
    ) -> list[VectorHit]:
        """Exact cosine scan scoped strictly to `case_id`."""
        if not case_id.strip():
            raise ValueError("case_id is mandatory to prevent cross-case leakage")
        with self._lock:
            rows = self._conn.execute(
                "SELECT * FROM ai_vector_chunks WHERE case_id = ?", (case_id,)
            ).fetchall()

        hits: list[VectorHit] = []
        for row in rows:
            meta = json.loads(str(row["metadata_json"]))
            if source_filter and meta.get("source_id") != source_filter:
                continue
            vec = json.loads(str(row["vector_json"]))
            score = cosine_similarity(query_vector, vec)
            hits.append(
                VectorHit(
                    chunk_id=str(row["chunk_id"]),
                    evidence_id=str(row["evidence_id"]),
                    parent_doc_id=str(row["parent_doc_id"]),
                    case_id=str(row["case_id"]),
                    score=round(score, 6),
                    text=str(row["text"]),
                    metadata=meta,
                )
            )
        hits.sort(key=lambda h: (-h.score, h.chunk_id))
        return hits[: max(1, top_k)]
