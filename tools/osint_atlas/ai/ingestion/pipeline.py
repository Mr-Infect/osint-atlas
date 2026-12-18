"""Case-scoped ingestion pipeline bridging IntelDB & EvidenceChunks.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from osint_atlas.ai.chunking.chunker import chunk_evidence_document
from osint_atlas.ai.embeddings.embedder import DeterministicHashEmbedder, EmbeddingProvider
from osint_atlas.ai.retrieval.vector_store import LocalVectorStore
from osint_atlas.intel_db import IntelligenceDatabase


@dataclass(frozen=True)
class IngestionStats:
    """Summary metrics produced after chunking & embedding case documents."""

    case_id: str
    documents_processed: int
    chunks_indexed: int
    warnings: tuple[str, ...] = ()


class EvidenceIngestionPipeline:
    """Chunks, deduplicates, embeds, and stores evidence scoped strictly to a case."""

    def __init__(
        self,
        vector_store: LocalVectorStore,
        *,
        embedder: EmbeddingProvider | None = None,
        max_chars: int = 480,
        overlap_chars: int = 80,
    ) -> None:
        self.vector_store = vector_store
        self.embedder: EmbeddingProvider = embedder or DeterministicHashEmbedder()
        self.max_chars = max_chars
        self.overlap_chars = overlap_chars

    def ingest_documents(
        self,
        documents: list[dict[str, Any]],
        *,
        case_id: str,
    ) -> IngestionStats:
        """Ingest document dicts containing doc_id, evidence_id, and content."""
        if not case_id.strip():
            raise ValueError("case_id is mandatory")
        total_chunks = 0
        warnings: list[str] = []

        for doc in documents:
            doc_id = str(doc.get("doc_id") or doc.get("id") or doc.get("evidence_id") or "")
            ev_id = str(doc.get("evidence_id") or doc_id)
            content = str(doc.get("content") or doc.get("body") or doc.get("raw_excerpt") or "")
            if not doc_id or not content.strip():
                warnings.append(f"Skipped empty document record: {doc_id or 'MISSING_ID'}")
                continue

            chunks = chunk_evidence_document(
                doc_id=doc_id,
                evidence_id=ev_id,
                case_id=case_id,
                text=content,
                max_chars=self.max_chars,
                overlap_chars=self.overlap_chars,
                metadata={
                    "title": str(doc.get("title", ev_id)),
                    "source_id": str(doc.get("source_id", "")),
                    "admiralty_grade": str(doc.get("admiralty_grade", "C3")),
                    "sha256": str(doc.get("sha256", "")),
                },
            )
            vectors = self.embedder.embed_batch([c.text for c in chunks])
            for chunk, vec in zip(chunks, vectors, strict=True):
                self.vector_store.upsert_chunk(chunk, vec)
            total_chunks += len(chunks)

        return IngestionStats(
            case_id=case_id,
            documents_processed=len(documents),
            chunks_indexed=total_chunks,
            warnings=tuple(warnings),
        )

    def sync_from_intel_db(self, db: IntelligenceDatabase, *, case_id: str) -> IngestionStats:
        """Ingest all evidence_objects and observations from IntelligenceDatabase for `case_id`."""
        with db.connect() as conn:
            rows = conn.execute(
                """
                SELECT e.evidence_id, e.source_id, e.sha256, e.raw_excerpt,
                       COALESCE(s.name, '') AS source_name,
                       COALESCE(s.reliability || s.credibility, 'F6') AS admiralty
                FROM evidence_objects e
                LEFT JOIN sources s ON e.source_id = s.source_id
                WHERE e.case_id = ?
                ORDER BY e.evidence_id
                """,
                (case_id,),
            ).fetchall()
        docs = [
            {
                "doc_id": f"DOC-{r['evidence_id']}",
                "evidence_id": str(r["evidence_id"]),
                "title": str(r["source_name"] or r["evidence_id"]),
                "content": str(r["raw_excerpt"]),
                "source_id": str(r["source_id"] or ""),
                "admiralty_grade": str(r["admiralty"]),
                "sha256": str(r["sha256"]),
            }
            for r in rows
            if str(r["raw_excerpt"]).strip()
        ]
        return self.ingest_documents(docs, case_id=case_id)
