"""Automated verification script for LAB-04-06."""

from __future__ import annotations

import sqlite3
import threading
from pathlib import Path

from osint_atlas.evidence_hash import verify_hash_list
from osint_atlas.evidence_pipeline import run_evidence_pipeline
from osint_atlas.lab_http_server import create_lab_server

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-04-06"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    server = create_lab_server(0, require_token="syn-pipe-token")
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        summary = run_evidence_pipeline(
            case_id="CASE-2026-PIPE-06",
            api_url=f"http://127.0.0.1:{port}/api/v1/records?limit=2",
            html_url=f"http://127.0.0.1:{port}/org",
            workspace=WORK_DIR,
            auth_token="syn-pipe-token",
        )
        assert summary["raw_files_manifested"] == 3
        assert summary["normalized_record_count"] == 5

        ok, msgs = verify_hash_list(WORK_DIR / "raw" / "manifest.json")
        assert ok, f"Manifest verify failed: {msgs}"

        with sqlite3.connect(WORK_DIR / "analytics.sqlite") as conn:
            rows = conn.execute(
                "SELECT entity_id, source_sha256 FROM collected_records ORDER BY entity_id"
            ).fetchall()
        assert len(rows) == 5
        assert all(len(r[1]) == 64 for r in rows)

        (WORK_DIR / "investigation-report.md").write_text(
            f"# Investigation Report ({summary['case_id']})\n\n"
            f"- Raw artifacts manifested & verified: {summary['raw_files_manifested']}\n"
            f"- Normalized lineage-tracked records: {summary['normalized_record_count']}\n",
            encoding="utf-8",
        )
    finally:
        server.shutdown()
        server.server_close()

    print("[PASS] LAB-04-06 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
