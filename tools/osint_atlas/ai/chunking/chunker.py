"""Provenance-preserving document chunking for intelligence RAG pipelines.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class EvidenceChunk:
    """Bounded text chunk carrying immutable evidence and parent provenance."""

    chunk_id: str
    parent_doc_id: str
    evidence_id: str
    case_id: str
    chunk_index: int
    total_chunks: int
    text: str
    char_start: int
    char_end: int
    content_hash: str
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class ParentDocumentRecord:
    """Original unsplit document metadata retained for full-context expansion."""

    doc_id: str
    evidence_id: str
    case_id: str
    title: str
    source_id: str
    admiralty_grade: str
    content_hash: str
    full_text: str


SENTENCE_BOUNDARY_RE = re.compile(r"(?<=[.!?])\s+|\n{2,}")


def sha256_text(text: str) -> str:
    """Return hex SHA-256 digest for normalized UTF-8 text."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def chunk_evidence_document(
    *,
    doc_id: str,
    evidence_id: str,
    case_id: str,
    text: str,
    max_chars: int = 480,
    overlap_chars: int = 80,
    deduplicate_exact: bool = True,
    metadata: dict[str, Any] | None = None,
) -> list[EvidenceChunk]:
    """Split evidence text into overlapping chunks without dropping provenance."""
    if max_chars < 64:
        raise ValueError("max_chars must be >= 64")
    if overlap_chars < 0 or overlap_chars >= max_chars:
        raise ValueError("overlap_chars must satisfy 0 <= overlap_chars < max_chars")
    cleaned = text.strip()
    if not cleaned:
        return []

    spans = _compute_chunk_spans(cleaned, max_chars=max_chars, overlap_chars=overlap_chars)
    seen_hashes: set[str] = set()
    raw_chunks: list[tuple[int, int, str, str]] = []
    for start, end in spans:
        segment = cleaned[start:end].strip()
        if not segment:
            continue
        digest = sha256_text(segment)
        if deduplicate_exact and digest in seen_hashes:
            continue
        seen_hashes.add(digest)
        raw_chunks.append((start, end, segment, digest))

    total = len(raw_chunks)
    meta = dict(metadata or {})
    out: list[EvidenceChunk] = []
    for idx, (start, end, segment, digest) in enumerate(raw_chunks):
        out.append(
            EvidenceChunk(
                chunk_id=f"{doc_id}#c{idx:03d}-{digest[:8]}",
                parent_doc_id=doc_id,
                evidence_id=evidence_id,
                case_id=case_id,
                chunk_index=idx,
                total_chunks=total,
                text=segment,
                char_start=start,
                char_end=end,
                content_hash=digest,
                metadata=meta,
            )
        )
    return out


def _compute_chunk_spans(text: str, *, max_chars: int, overlap_chars: int) -> list[tuple[int, int]]:
    """Compute character offsets snapping cleanly to sentence/paragraph breaks where possible."""
    n = len(text)
    if n <= max_chars:
        return [(0, n)]

    spans: list[tuple[int, int]] = []
    start = 0
    step_floor = max(32, max_chars - overlap_chars)

    while start < n:
        raw_end = min(n, start + max_chars)
        end = raw_end
        if raw_end < n:
            window = text[start:raw_end]
            last_break = max(
                window.rfind("\n\n"), window.rfind(". "), window.rfind("! "), window.rfind("? ")
            )
            if last_break >= step_floor // 2:
                end = start + last_break + 1
        spans.append((start, end))
        if end >= n:
            break
        next_start = max(start + 1, end - overlap_chars)
        start = next_start
    return spans
