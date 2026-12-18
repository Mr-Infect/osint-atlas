"""Unified SQLite + FTS5 Intelligence Database with parameterized queries (`Local processing`).

Implements versioned migrations (`schema_migrations`), foreign keys, full 12-entity core schema
(cases, sources, evidence_objects, observations, entities, relationships, events, indicators,
hypotheses, assessments, reports, audit_events) plus reversible merge audit logs & FTS5 search.
MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sqlite3
import sys
from collections.abc import Sequence
from datetime import datetime, timezone
from pathlib import Path

from osint_atlas.logging_utils import configure_logging


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


MIGRATIONS: list[tuple[int, str, str]] = [
    (
        1,
        "initial_12_table_core_and_fts5",
        """
        PRAGMA foreign_keys = ON;
        CREATE TABLE IF NOT EXISTS schema_migrations (
            version INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            applied_utc TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS cases (
            case_id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            scope TEXT NOT NULL,
            pirs_json TEXT NOT NULL DEFAULT '[]',
            status TEXT NOT NULL DEFAULT 'active',
            created_utc TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS sources (
            source_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            source_type TEXT NOT NULL,
            reliability TEXT NOT NULL DEFAULT 'F',
            credibility TEXT NOT NULL DEFAULT '6',
            root_origin_id TEXT NOT NULL,
            created_utc TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS evidence_objects (
            evidence_id TEXT PRIMARY KEY,
            case_id TEXT NOT NULL REFERENCES cases(case_id) ON DELETE CASCADE,
            source_id TEXT NOT NULL REFERENCES sources(source_id),
            sha256 TEXT NOT NULL,
            byte_size INTEGER NOT NULL,
            classification TEXT NOT NULL DEFAULT 'TLP:GREEN',
            acquired_utc TEXT NOT NULL,
            raw_excerpt TEXT NOT NULL DEFAULT ''
        );
        CREATE TABLE IF NOT EXISTS observations (
            observation_id TEXT PRIMARY KEY,
            case_id TEXT NOT NULL REFERENCES cases(case_id) ON DELETE CASCADE,
            evidence_id TEXT NOT NULL REFERENCES evidence_objects(evidence_id),
            record_type TEXT NOT NULL,
            original_value TEXT NOT NULL,
            normalized_value TEXT NOT NULL,
            observed_utc TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS entities (
            entity_id TEXT PRIMARY KEY,
            case_id TEXT NOT NULL REFERENCES cases(case_id) ON DELETE CASCADE,
            entity_type TEXT NOT NULL,
            canonical_name TEXT NOT NULL,
            merged_into_id TEXT REFERENCES entities(entity_id),
            attributes_json TEXT NOT NULL DEFAULT '{}'
        );
        CREATE TABLE IF NOT EXISTS entity_merge_audit (
            merge_id INTEGER PRIMARY KEY AUTOINCREMENT,
            case_id TEXT NOT NULL REFERENCES cases(case_id),
            source_entity_id TEXT NOT NULL,
            target_entity_id TEXT NOT NULL,
            action TEXT NOT NULL,
            analyst_note TEXT NOT NULL,
            timestamp_utc TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS relationships (
            rel_id TEXT PRIMARY KEY,
            case_id TEXT NOT NULL REFERENCES cases(case_id) ON DELETE CASCADE,
            source_entity_id TEXT NOT NULL REFERENCES entities(entity_id),
            target_entity_id TEXT NOT NULL REFERENCES entities(entity_id),
            rel_type TEXT NOT NULL,
            evidence_id TEXT NOT NULL REFERENCES evidence_objects(evidence_id),
            confidence TEXT NOT NULL DEFAULT 'moderate'
        );
        CREATE TABLE IF NOT EXISTS events (
            event_id TEXT PRIMARY KEY,
            case_id TEXT NOT NULL REFERENCES cases(case_id) ON DELETE CASCADE,
            utc_timestamp TEXT NOT NULL,
            original_timestamp TEXT NOT NULL,
            title TEXT NOT NULL,
            evidence_id TEXT NOT NULL REFERENCES evidence_objects(evidence_id)
        );
        CREATE TABLE IF NOT EXISTS indicators (
            indicator_id TEXT PRIMARY KEY,
            case_id TEXT NOT NULL REFERENCES cases(case_id) ON DELETE CASCADE,
            ioc_type TEXT NOT NULL,
            raw_value TEXT NOT NULL,
            defanged_value TEXT NOT NULL,
            evidence_id TEXT NOT NULL REFERENCES evidence_objects(evidence_id),
            confidence TEXT NOT NULL DEFAULT 'moderate'
        );
        CREATE TABLE IF NOT EXISTS hypotheses (
            hypothesis_id TEXT PRIMARY KEY,
            case_id TEXT NOT NULL REFERENCES cases(case_id) ON DELETE CASCADE,
            title TEXT NOT NULL,
            inconsistency_score REAL NOT NULL DEFAULT 0.0,
            status TEXT NOT NULL DEFAULT 'active'
        );
        CREATE TABLE IF NOT EXISTS assessments (
            assessment_id TEXT PRIMARY KEY,
            case_id TEXT NOT NULL REFERENCES cases(case_id) ON DELETE CASCADE,
            summary TEXT NOT NULL,
            confidence TEXT NOT NULL,
            likelihood TEXT NOT NULL,
            cited_evidence_json TEXT NOT NULL,
            approved_by TEXT NOT NULL DEFAULT '',
            created_utc TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS reports (
            report_id TEXT PRIMARY KEY,
            case_id TEXT NOT NULL REFERENCES cases(case_id) ON DELETE CASCADE,
            title TEXT NOT NULL,
            format TEXT NOT NULL,
            tlp TEXT NOT NULL,
            content TEXT NOT NULL,
            created_utc TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS audit_events (
            audit_id INTEGER PRIMARY KEY AUTOINCREMENT,
            case_id TEXT,
            actor TEXT NOT NULL,
            action TEXT NOT NULL,
            details_json TEXT NOT NULL,
            timestamp_utc TEXT NOT NULL
        );
        CREATE VIRTUAL TABLE IF NOT EXISTS evidence_fts USING fts5(
            evidence_id UNINDEXED,
            case_id UNINDEXED,
            title_or_source,
            body
        );
        """,
    ),
]


class IntelligenceDatabase:
    """Thread-safe parameterized SQLite + FTS5 persistence layer."""

    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.migrate()

    def connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON;")
        return conn

    def migrate(self) -> list[int]:
        """Run pending versioned schema migrations cleanly."""
        applied_now: list[int] = []
        with self.connect() as conn:
            conn.execute(
                "CREATE TABLE IF NOT EXISTS schema_migrations "
                "(version INTEGER PRIMARY KEY, name TEXT NOT NULL, applied_utc TEXT NOT NULL)"
            )
            existing = {
                r[0] for r in conn.execute("SELECT version FROM schema_migrations").fetchall()
            }
            for ver, name, ddl in MIGRATIONS:
                if ver in existing:
                    continue
                conn.executescript(ddl)
                conn.execute(
                    "INSERT INTO schema_migrations (version, name, applied_utc) VALUES (?, ?, ?)",
                    (ver, name, _utc_now()),
                )
                applied_now.append(ver)
            conn.commit()
        return applied_now

    def log_audit(
        self,
        conn: sqlite3.Connection,
        *,
        case_id: str | None,
        actor: str,
        action: str,
        details: dict[str, object],
    ) -> None:
        conn.execute(
            "INSERT INTO audit_events (case_id, actor, action, details_json, timestamp_utc) "
            "VALUES (?, ?, ?, ?, ?)",
            (case_id, actor, action, json.dumps(details), _utc_now()),
        )

    def create_case(
        self, case_id: str, title: str, scope: str, pirs: list[str] | None = None
    ) -> None:
        with self.connect() as conn:
            conn.execute(
                "INSERT OR REPLACE INTO cases (case_id, title, scope, pirs_json, created_utc) "
                "VALUES (?, ?, ?, ?, ?)",
                (case_id, title, scope, json.dumps(pirs or []), _utc_now()),
            )
            self.log_audit(
                conn,
                case_id=case_id,
                actor="system",
                action="CASE_UPSERT",
                details={"title": title},
            )
            conn.commit()

    def register_source(
        self,
        source_id: str,
        name: str,
        source_type: str,
        *,
        reliability: str = "C",
        credibility: str = "3",
        root_origin_id: str | None = None,
    ) -> None:
        with self.connect() as conn:
            conn.execute(
                "INSERT OR REPLACE INTO sources (source_id, name, source_type, reliability, "
                "credibility, root_origin_id, created_utc) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (
                    source_id,
                    name,
                    source_type,
                    reliability,
                    credibility,
                    root_origin_id or source_id,
                    _utc_now(),
                ),
            )
            conn.commit()

    def add_evidence(
        self,
        *,
        evidence_id: str,
        case_id: str,
        source_id: str,
        sha256: str,
        byte_size: int,
        raw_excerpt: str,
        classification: str = "TLP:GREEN",
    ) -> None:
        with self.connect() as conn:
            conn.execute(
                "INSERT OR REPLACE INTO evidence_objects (evidence_id, case_id, source_id, sha256, "
                "byte_size, classification, acquired_utc, raw_excerpt) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    evidence_id,
                    case_id,
                    source_id,
                    sha256,
                    byte_size,
                    classification,
                    _utc_now(),
                    raw_excerpt,
                ),
            )
            conn.execute("DELETE FROM evidence_fts WHERE evidence_id = ?", (evidence_id,))
            conn.execute(
                "INSERT INTO evidence_fts (evidence_id, case_id, title_or_source, body) "
                "VALUES (?, ?, ?, ?)",
                (evidence_id, case_id, source_id, raw_excerpt),
            )
            self.log_audit(
                conn,
                case_id=case_id,
                actor="pipeline",
                action="EVIDENCE_ADDED",
                details={"evidence_id": evidence_id, "sha256": sha256},
            )
            conn.commit()

    def merge_entities_reversible(
        self,
        *,
        case_id: str,
        source_entity_id: str,
        target_entity_id: str,
        note: str,
        actor: str = "analyst",
    ) -> None:
        with self.connect() as conn:
            conn.execute(
                "UPDATE entities SET merged_into_id = ? WHERE entity_id = ? AND case_id = ?",
                (target_entity_id, source_entity_id, case_id),
            )
            conn.execute(
                "INSERT INTO entity_merge_audit (case_id, source_entity_id, target_entity_id, "
                "action, analyst_note, timestamp_utc) VALUES (?, ?, ?, 'MERGE', ?, ?)",
                (case_id, source_entity_id, target_entity_id, note, _utc_now()),
            )
            self.log_audit(
                conn,
                case_id=case_id,
                actor=actor,
                action="ENTITY_MERGE",
                details={"from": source_entity_id, "to": target_entity_id},
            )
            conn.commit()

    def revert_entity_merge(
        self, *, case_id: str, entity_id: str, note: str, actor: str = "analyst"
    ) -> None:
        with self.connect() as conn:
            conn.execute(
                "UPDATE entities SET merged_into_id = NULL WHERE entity_id = ? AND case_id = ?",
                (entity_id, case_id),
            )
            conn.execute(
                "INSERT INTO entity_merge_audit (case_id, source_entity_id, target_entity_id, "
                "action, analyst_note, timestamp_utc) VALUES (?, ?, '', 'UNMERGE', ?, ?)",
                (case_id, entity_id, note, _utc_now()),
            )
            self.log_audit(
                conn,
                case_id=case_id,
                actor=actor,
                action="ENTITY_UNMERGE",
                details={"entity_id": entity_id},
            )
            conn.commit()

    def search_fts(
        self, query: str, *, case_id: str | None = None, limit: int = 20
    ) -> list[dict[str, object]]:
        """Full-text FTS5 BM25 query constrained safely against injection."""
        q_clean = " ".join(
            tok
            for tok in query.replace('"', " ").split()
            if tok.isalnum() or "-" in tok or "." in tok
        )
        if not q_clean:
            return []
        fts_expr = " ".join(f'"{tok}"' for tok in q_clean.split())
        with self.connect() as conn:
            if case_id:
                rows = conn.execute(
                    "SELECT evidence_id, case_id, title_or_source, "
                    "snippet(evidence_fts, 3, '[', ']', '...', 12) AS snip, bm25(evidence_fts) "
                    "AS rank FROM evidence_fts WHERE evidence_fts MATCH ? AND case_id = ? "
                    "ORDER BY rank LIMIT ?",
                    (fts_expr, case_id, limit),
                ).fetchall()
            else:
                rows = conn.execute(
                    "SELECT evidence_id, case_id, title_or_source, "
                    "snippet(evidence_fts, 3, '[', ']', '...', 12) AS snip, bm25(evidence_fts) "
                    "AS rank FROM evidence_fts WHERE evidence_fts MATCH ? ORDER BY rank LIMIT ?",
                    (fts_expr, limit),
                ).fetchall()
            return [dict(r) for r in rows]


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-db."""
    p = argparse.ArgumentParser(
        prog="osint-db",
        description="Manage & migrate the OSINT-ATLAS SQLite + FTS5 Intelligence Database.",
    )
    p.add_argument("--db", default="lab-work/atlas_intel.sqlite", help="SQLite DB file path")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("migrate", help="Apply schema migrations and print current version")
    sub.add_parser("stats", help="Show table counts in unified SQLite database")
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-db."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        db = IntelligenceDatabase(Path(args.db))
        if args.cmd == "migrate":
            print(json.dumps({"db": str(db.db_path), "status": "migrated"}, indent=2))
        else:
            tables = (
                "cases",
                "sources",
                "evidence_objects",
                "observations",
                "entities",
                "relationships",
                "events",
                "indicators",
                "hypotheses",
                "assessments",
                "reports",
                "audit_events",
            )
            counts: dict[str, int] = {}
            with db.connect() as conn:
                for t in tables:
                    counts[t] = int(conn.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0])
            print(json.dumps({"db": str(db.db_path), "table_counts": counts}, indent=2))
        return 0
    except (OSError, sqlite3.Error, ValueError) as exc:
        logger.error("Intelligence DB failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
