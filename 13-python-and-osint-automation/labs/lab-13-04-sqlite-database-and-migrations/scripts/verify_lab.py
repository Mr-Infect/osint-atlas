#!/usr/bin/env python3
"""Verification script for LAB-13-04: 12-Table Intelligence Database, Migrations & Reversible Merges."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-13-04"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-13-04-sqlite-database-and-migrations"


def main() -> int:
    from osint_atlas.intel_db import IntelligenceDatabase
    db = IntelligenceDatabase(WORK_DIR / "intel_lab.sqlite")
    assert db.migrate() == [], "Second migrate() call must be idempotent (0 pending)"
    with db.connect() as conn:
        row = conn.execute("SELECT merged_into_id FROM entities WHERE entity_id = 'E2'").fetchone()
        aud = conn.execute("SELECT COUNT(*) FROM entity_merge_audit").fetchone()[0]
    assert row[0] is None and aud >= 2
    print(f"[{LAB_ID}] PASS: Verified idempotent migrations & full reversible entity merge ledger.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
