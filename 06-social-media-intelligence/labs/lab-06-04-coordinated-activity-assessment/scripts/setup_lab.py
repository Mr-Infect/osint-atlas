"""Setup script for LAB-06-04."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
SRC_DS = REPO_ROOT / "06-social-media-intelligence" / "datasets" / "synthetic-social-small"
WORK_DIR = REPO_ROOT / "lab-work" / "lab-06-04"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    accts = json.loads((SRC_DS / "accounts.json").read_text(encoding="utf-8"))
    for a in accts:
        a.pop("cohort_ground_truth", None)
    (WORK_DIR / "accounts_blind.json").write_text(json.dumps(accts, indent=2), encoding="utf-8")

    posts = json.loads((SRC_DS / "posts.json").read_text(encoding="utf-8"))
    for p in posts:
        p.pop("ground_truth_label", None)
    (WORK_DIR / "posts_blind.json").write_text(json.dumps(posts, indent=2), encoding="utf-8")

    shutil.copy2(SRC_DS / "edges.json", WORK_DIR / "edges.json")
    print(f"[OK] LAB-06-04 workspace prepared at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
