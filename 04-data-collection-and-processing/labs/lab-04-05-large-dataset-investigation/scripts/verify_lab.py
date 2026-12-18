"""Automated verification script for LAB-04-05."""

from __future__ import annotations

import csv
import sqlite3
from pathlib import Path

from osint_atlas.csv_cleaner import clean_csv_file
from osint_atlas.timestamp_utils import normalize_timestamp_utc

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-04-05"


def main() -> int:
    raw_csv = WORK_DIR / "bulk-100k.csv"
    clean_csv = WORK_DIR / "clean-100k.csv"
    assert raw_csv.is_file(), "Run setup_lab.py first."

    rep = clean_csv_file(raw_csv, clean_csv, dedup_key="entity_id")
    assert rep.rows_read == 100_000
    assert rep.rows_written == 95_000
    assert rep.duplicates_collapsed == 5_000
    assert rep.conflicts_detected > 0

    db_path = WORK_DIR / "bulk.sqlite"
    invalid_ts = 0
    with sqlite3.connect(db_path) as conn:
        conn.execute("DROP TABLE IF EXISTS entities")
        conn.execute(
            "CREATE TABLE entities (entity_id TEXT PRIMARY KEY, name TEXT, status TEXT, category TEXT, updated_utc TEXT)"
        )
        batch: list[tuple[str, str, str, str, str]] = []
        with clean_csv.open("r", encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                try:
                    utc = normalize_timestamp_utc(row["updated_raw"])
                except ValueError:
                    utc = ""
                    invalid_ts += 1
                batch.append((row["entity_id"], row["name"], row["status"], row["category"], utc))
                if len(batch) >= 10_000:
                    conn.executemany("INSERT INTO entities VALUES (?, ?, ?, ?, ?)", batch)
                    batch.clear()
            if batch:
                conn.executemany("INSERT INTO entities VALUES (?, ?, ?, ?, ?)", batch)
        conn.execute("CREATE INDEX idx_cat ON entities(category)")
        conn.commit()

        total_db = conn.execute("SELECT COUNT(*) FROM entities").fetchone()[0]
        non_noise = conn.execute("SELECT COUNT(*) FROM entities WHERE category != ?", ("noise",)).fetchone()[0]
        assert total_db == 95_000
        assert non_noise > 60_000
        assert invalid_ts > 0

    print("[PASS] LAB-04-05 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
