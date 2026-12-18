"""Automated verification script for LAB-05-01."""

from __future__ import annotations

import csv
from pathlib import Path

from osint_atlas.entity_resolver import resolve_csv_records, score_record_pair

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-05-01"


def main() -> int:
    csv_path = WORK_DIR / "candidate_profiles.csv"
    assert csv_path.is_file(), "Run setup_lab.py first."

    links = resolve_csv_records(csv_path, auto_threshold=0.72, review_threshold=0.45)
    auto_pairs = {(c.left_id, c.right_id) for c in links if c.decision_band == "candidate_link"}
    assert auto_pairs == {("P-01", "P-02")}, f"Expected only (P-01, P-02), got {auto_pairs}"

    with csv_path.open("r", encoding="utf-8", newline="") as f:
        by_id = {row["record_id"]: row for row in csv.DictReader(f)}

    collision_eval = score_record_pair(by_id["P-01"], by_id["P-03"])
    assert len(collision_eval.conflicts) == 2
    assert collision_eval.decision_band == "non_match"

    print("[PASS] LAB-05-01 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
