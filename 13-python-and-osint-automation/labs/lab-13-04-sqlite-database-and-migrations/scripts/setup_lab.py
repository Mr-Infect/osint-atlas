#!/usr/bin/env python3
"""Setup script for LAB-13-04: 12-Table Intelligence Database, Migrations & Reversible Merges."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-13-04"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-13-04-sqlite-database-and-migrations"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    from osint_atlas.intel_db import IntelligenceDatabase
    db = IntelligenceDatabase(WORK_DIR / "intel_lab.sqlite")
    db.create_case("C-1304", "DB Lab Case", "Localhost sandbox")
    with db.connect() as conn:
        conn.execute("INSERT OR REPLACE INTO entities (entity_id, case_id, entity_type, canonical_name) VALUES ('E1', 'C-1304', 'org', 'Northbridge LLC')")
        conn.execute("INSERT OR REPLACE INTO entities (entity_id, case_id, entity_type, canonical_name) VALUES ('E2', 'C-1304', 'org', 'Northbridge Ltd')")
        conn.commit()
    db.merge_entities_reversible(case_id="C-1304", source_entity_id="E2", target_entity_id="E1", note="Match test")
    db.revert_entity_merge(case_id="C-1304", entity_id="E2", note="Distinct incorporation jurisdiction")
    print(f"[{LAB_ID}] Tested SQLite migrations & reversible merge audit at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
