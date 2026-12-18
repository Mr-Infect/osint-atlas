"""Setup script for LAB-05-01."""

from __future__ import annotations

import csv
import json
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-05-01"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    raw = json.loads((LAB_DIR / "fixtures" / "candidate_profiles.json").read_text(encoding="utf-8"))
    (WORK_DIR / "candidate_profiles.json").write_text(json.dumps(raw, indent=2), encoding="utf-8")
    profiles = raw["profiles"]
    fieldnames = list(profiles[0].keys())
    with (WORK_DIR / "candidate_profiles.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(profiles)
    print(f"[OK] LAB-05-01 workspace prepared at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
