"""End-to-end evidence collection and provenance pipeline for Module 04.

Collects authorized HTTP/HTML + API endpoints, preserves raw bytes, generates a
SHA-256 manifest, normalizes records with full source lineage, and loads them
into an indexed SQLite analytical database.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sqlite3
import sys
import urllib.request
from collections.abc import Sequence
from datetime import datetime, timezone
from pathlib import Path

from osint_atlas.api_collector import collect_paginated_api
from osint_atlas.json_normalizer import extract_records, write_normalized_records
from osint_atlas.logging_utils import configure_logging
from osint_atlas.manifest_gen import generate_manifest, write_manifest
from osint_atlas.structured_extractor import extract_html_structure


def run_evidence_pipeline(
    case_id: str,
    api_url: str,
    html_url: str,
    workspace: Path,
    auth_token: str | None = None,
) -> dict[str, object]:
    """Execute full ELT collection, manifest hashing, normalization, and SQLite load."""
    workspace.mkdir(parents=True, exist_ok=True)
    raw_dir = workspace / "raw"
    raw_dir.mkdir(exist_ok=True)

    # 1. Collect paginated API
    api_pages = collect_paginated_api(
        start_url=api_url,
        output_dir=workspace,
        auth_token=auth_token,
        rps=10.0,
        timeout=5.0,
    )

    # 2. Collect raw HTML notice page
    req = urllib.request.Request(html_url, headers={"User-Agent": "OSINT-ATLAS-Pipeline/0.1"})
    with urllib.request.urlopen(req, timeout=5.0) as resp:
        html_bytes = resp.read()
    html_file = raw_dir / "organization-page.html"
    html_file.write_bytes(html_bytes)
    html_hash = hashlib.sha256(html_bytes).hexdigest()

    # 3. Generate SHA-256 manifest over all raw acquisitions
    manifest = generate_manifest(raw_dir, case_id=case_id, collector="osint-pipeline")
    write_manifest(manifest, raw_dir / "manifest.json")

    # 4. Transform with explicit lineage fields
    normalized_rows: list[dict[str, object]] = []
    for page in api_pages:
        page_data = json.loads((raw_dir / page.raw_file).read_text(encoding="utf-8"))
        for rec in extract_records(page_data, record_path="records"):
            rec["source_url"] = page.url
            rec["source_sha256"] = page.sha256
            rec["collected_utc"] = page.fetched_utc
            normalized_rows.append(rec)

    html_struct = extract_html_structure(html_file)
    for row in html_struct.get("tables", [[]])[0] if html_struct.get("tables") else []:  # type: ignore[index]
        enriched = dict(row)
        enriched["source_url"] = html_url
        enriched["source_sha256"] = html_hash
        enriched["collected_utc"] = datetime.now(timezone.utc).isoformat()
        normalized_rows.append(enriched)

    norm_jsonl = workspace / "normalized" / "records.jsonl"
    write_normalized_records(normalized_rows, norm_jsonl, fmt="jsonl")

    # 5. Load into indexed SQLite analytical store
    db_path = workspace / "analytics.sqlite"
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS collected_records ("
            "row_id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "entity_id TEXT, name TEXT, status TEXT, "
            "source_url TEXT, source_sha256 TEXT, collected_utc TEXT)"
        )
        conn.execute("DELETE FROM collected_records")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_entity_id ON collected_records(entity_id)")
        for r in normalized_rows:
            conn.execute(
                "INSERT INTO collected_records "
                "(entity_id, name, status, source_url, source_sha256, collected_utc) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (
                    str(r.get("entity_id", r.get("id", ""))),
                    str(r.get("name", "")),
                    str(r.get("status", "")),
                    str(r.get("source_url", "")),
                    str(r.get("source_sha256", "")),
                    str(r.get("collected_utc", "")),
                ),
            )
        conn.commit()

    summary = {
        "case_id": case_id,
        "api_pages_collected": len(api_pages),
        "raw_files_manifested": manifest["file_count"],
        "normalized_record_count": len(normalized_rows),
        "sqlite_db": str(db_path),
    }
    (workspace / "pipeline-summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )
    return summary


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-pipeline."""
    parser = argparse.ArgumentParser(
        prog="osint-pipeline",
        description="Run full ELT OSINT evidence collection, manifest, and SQLite load.",
    )
    parser.add_argument("--case-id", required=True)
    parser.add_argument("--api-url", required=True)
    parser.add_argument("--html-url", required=True)
    parser.add_argument("-w", "--workspace", type=Path, required=True)
    parser.add_argument("--token", default=None)
    parser.add_argument(
        "--log-level", default="WARNING", choices=("DEBUG", "INFO", "WARNING", "ERROR")
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-pipeline."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level)

    try:
        res = run_evidence_pipeline(
            case_id=args.case_id,
            api_url=args.api_url,
            html_url=args.html_url,
            workspace=args.workspace,
            auth_token=args.token,
        )
        print(json.dumps(res, indent=2))
        return 0
    except (OSError, ValueError, RuntimeError, json.JSONDecodeError, sqlite3.Error) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
