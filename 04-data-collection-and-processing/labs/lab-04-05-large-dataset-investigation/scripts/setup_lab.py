"""Setup script for LAB-04-05: generates 100,000 messy synthetic CSV rows deterministically."""

from __future__ import annotations

import csv
import random
import shutil
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-04-05"


def main() -> int:
    if WORK_DIR.exists():
        shutil.rmtree(WORK_DIR)
    WORK_DIR.mkdir(parents=True)

    rng = random.Random(497045)
    out_csv = WORK_DIR / "bulk-100k.csv"
    statuses = ("Active", "Inactive", "Review", "N/A")
    categories = ("civic", "logistics", "biotech", "noise")

    with out_csv.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["entity_id", "name", "status", "category", "updated_raw"])
        for i in range(100_000):
            if i < 95_000:
                eid = f"ENT-{i:06d}"
                status = statuses[i % len(statuses)]
            else:
                # 5,000 deliberate duplicates with potential status contradictions
                eid = f"ENT-{(i - 95_000):06d}"
                status = "Dissolved" if i % 2 == 0 else "Active"

            cat = categories[rng.randrange(len(categories))]
            name = f"  Synthetic\u00a0Org {eid}  " if i % 10 == 0 else f"Synthetic Org {eid}"
            if i % 25 == 0:
                ts = "not-a-date"
            elif i % 7 == 0:
                ts = "2026-11-15T12:00:00Z"
            else:
                ts = "1794744000"
            writer.writerow([eid, name, status, cat, ts])

    print(f"Generated 100,000 synthetic rows at {out_csv}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
