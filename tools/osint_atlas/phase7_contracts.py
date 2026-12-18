"""Deterministic Phase 7 preparation interfaces & SQLite Workbench adapter (`Local processing`).

Defines strictly typed Protocol contracts for future Phase 7 AI/RAG read/assist workflows
while remaining 100% deterministic and template-driven in Phase 6 (zero LLM code). Every finding
and report adapter mandates traceable `evidence_ref` identifiers and explicit analyst approval.
MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol, runtime_checkable

from osint_atlas.intel_db import IntelligenceDatabase


@dataclass(frozen=True)
class ProvenanceRef:
    """Traceable citation pointer for deterministic evidence verification."""

    evidence_id: str
    sha256: str
    source_id: str


@runtime_checkable
class DocumentRetriever(Protocol):
    def search_documents(
        self, query: str, *, case_id: str | None = None, limit: int = 10
    ) -> list[dict[str, object]]: ...


@runtime_checkable
class EvidenceRetriever(Protocol):
    def get_evidence(self, evidence_id: str) -> dict[str, object] | None: ...


@runtime_checkable
class EntityRetriever(Protocol):
    def list_entities(self, case_id: str) -> list[dict[str, object]]: ...


@runtime_checkable
class GraphQuerier(Protocol):
    def list_relationships(self, case_id: str) -> list[dict[str, object]]: ...


@runtime_checkable
class TimelineQuerier(Protocol):
    def list_timeline_events(self, case_id: str) -> list[dict[str, object]]: ...


@runtime_checkable
class SourceMetadataRetriever(Protocol):
    def get_source(self, source_id: str) -> dict[str, object] | None: ...


@runtime_checkable
class FindingRecorder(Protocol):
    def record_finding(
        self,
        *,
        assessment_id: str,
        case_id: str,
        summary: str,
        confidence: str,
        likelihood: str,
        evidence_ids: list[str],
    ) -> dict[str, object]: ...


@runtime_checkable
class CitationValidator(Protocol):
    def validate_citations(
        self, case_id: str, cited_evidence_ids: list[str]
    ) -> dict[str, object]: ...


@runtime_checkable
class ReportGeneratorAdapter(Protocol):
    def generate_structured_report(
        self, case_id: str, *, tlp: str = "TLP:GREEN"
    ) -> dict[str, object]: ...


@runtime_checkable
class AnalystApprovalGate(Protocol):
    def approve_assessment(self, assessment_id: str, *, reviewer: str) -> dict[str, object]: ...


class DeterministicWorkbenchAdapter:
    """Concrete SQLite-backed implementation of all 10 Phase 7 retrieval & governance protocols."""

    def __init__(self, db: IntelligenceDatabase) -> None:
        self.db = db

    def search_documents(
        self, query: str, *, case_id: str | None = None, limit: int = 10
    ) -> list[dict[str, object]]:
        return self.db.search_fts(query, case_id=case_id, limit=limit)

    def get_evidence(self, evidence_id: str) -> dict[str, object] | None:
        with self.db.connect() as conn:
            row = conn.execute(
                "SELECT * FROM evidence_objects WHERE evidence_id = ?", (evidence_id,)
            ).fetchone()
            return dict(row) if row else None

    def list_entities(self, case_id: str) -> list[dict[str, object]]:
        with self.db.connect() as conn:
            rows = conn.execute(
                "SELECT * FROM entities WHERE case_id = ? ORDER BY entity_id", (case_id,)
            ).fetchall()
            return [dict(r) for r in rows]

    def list_relationships(self, case_id: str) -> list[dict[str, object]]:
        with self.db.connect() as conn:
            rows = conn.execute(
                "SELECT * FROM relationships WHERE case_id = ? ORDER BY rel_id", (case_id,)
            ).fetchall()
            return [dict(r) for r in rows]

    def list_timeline_events(self, case_id: str) -> list[dict[str, object]]:
        with self.db.connect() as conn:
            rows = conn.execute(
                "SELECT * FROM events WHERE case_id = ? ORDER BY utc_timestamp", (case_id,)
            ).fetchall()
            return [dict(r) for r in rows]

    def get_source(self, source_id: str) -> dict[str, object] | None:
        with self.db.connect() as conn:
            row = conn.execute("SELECT * FROM sources WHERE source_id = ?", (source_id,)).fetchone()
            return dict(row) if row else None

    def validate_citations(self, case_id: str, cited_evidence_ids: list[str]) -> dict[str, object]:
        with self.db.connect() as conn:
            present = {
                str(r[0])
                for r in conn.execute(
                    "SELECT evidence_id FROM evidence_objects WHERE case_id = ?", (case_id,)
                ).fetchall()
            }
        missing = [eid for eid in cited_evidence_ids if eid not in present]
        return {
            "valid": len(missing) == 0 and len(cited_evidence_ids) > 0,
            "missing_evidence_ids": missing,
        }

    def record_finding(
        self,
        *,
        assessment_id: str,
        case_id: str,
        summary: str,
        confidence: str,
        likelihood: str,
        evidence_ids: list[str],
    ) -> dict[str, object]:
        cit = self.validate_citations(case_id, evidence_ids)
        if not cit["valid"]:
            raise ValueError(f"Blocked uncited or invalid finding citations: {cit}")
        from datetime import datetime, timezone

        now = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
        with self.db.connect() as conn:
            conn.execute(
                "INSERT OR REPLACE INTO assessments (assessment_id, case_id, summary, confidence, "
                "likelihood, cited_evidence_json, approved_by, created_utc) "
                "VALUES (?, ?, ?, ?, ?, ?, '', ?)",
                (assessment_id, case_id, summary, confidence, likelihood, str(evidence_ids), now),
            )
            self.db.log_audit(
                conn,
                case_id=case_id,
                actor="analyst",
                action="FINDING_STAGED",
                details={"assessment_id": assessment_id},
            )
            conn.commit()
        return {"assessment_id": assessment_id, "status": "staged_pending_approval"}

    def approve_assessment(self, assessment_id: str, *, reviewer: str) -> dict[str, object]:
        if not reviewer.strip():
            raise ValueError("Reviewer identifier required for human approval.")
        with self.db.connect() as conn:
            conn.execute(
                "UPDATE assessments SET approved_by = ? WHERE assessment_id = ?",
                (reviewer, assessment_id),
            )
            self.db.log_audit(
                conn,
                case_id=None,
                actor=reviewer,
                action="FINDING_APPROVED",
                details={"assessment_id": assessment_id},
            )
            conn.commit()
        return {"assessment_id": assessment_id, "approved_by": reviewer}

    def generate_structured_report(
        self, case_id: str, *, tlp: str = "TLP:GREEN"
    ) -> dict[str, object]:
        with self.db.connect() as conn:
            case_row = conn.execute("SELECT * FROM cases WHERE case_id = ?", (case_id,)).fetchone()
            approved = [
                dict(r)
                for r in conn.execute(
                    "SELECT * FROM assessments WHERE case_id = ? AND approved_by != ''", (case_id,)
                ).fetchall()
            ]
        if not case_row:
            raise ValueError(f"Unknown case_id '{case_id}'")
        return {
            "case_id": case_id,
            "tlp": tlp,
            "title": str(case_row["title"]),
            "approved_findings_count": len(approved),
            "approved_findings": approved,
            "deterministic_generation": True,
        }
