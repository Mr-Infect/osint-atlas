"""Setup script for LAB-05-02."""

from __future__ import annotations

import csv
from pathlib import Path

from osint_atlas.identity_dataset_gen import generate_identity_dataset

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-05-02"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    ds_dir = WORK_DIR / "dataset"
    generate_identity_dataset(ds_dir, count=500, seed=20260502)

    # Strip ground-truth columns into a blind CSV for realistic testing
    with (ds_dir / "identities.csv").open("r", encoding="utf-8", newline="") as fin:
        reader = csv.DictReader(fin)
        blind_cols = [c for c in (reader.fieldnames or []) if c not in ("true_entity_id", "collision_tag")]
        with (WORK_DIR / "records_blind.csv").open("w", encoding="utf-8", newline="") as fout:
            writer = csv.DictWriter(fout, fieldnames=blind_cols)
            writer.writeheader()
            for row in reader:
                writer.writerow({k: row[k] for k in blind_cols})

    print(f"[OK] LAB-05-02 workspace prepared at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
