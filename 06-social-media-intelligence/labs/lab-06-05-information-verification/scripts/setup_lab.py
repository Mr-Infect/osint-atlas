"""Setup script for LAB-06-05."""

from __future__ import annotations

import shutil
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
SRC_DS = REPO_ROOT / "06-social-media-intelligence" / "datasets" / "synthetic-social-small"
WORK_DIR = REPO_ROOT / "lab-work" / "lab-06-05"


def main() -> int:
    ev_dir = WORK_DIR / "evidence"
    ev_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SRC_DS / "posts.json", ev_dir / "posts.json")
    shutil.copy2(LAB_DIR / "fixtures" / "municipal_archive.json", ev_dir / "municipal_archive.json")
    print(f"[OK] LAB-06-05 workspace prepared at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
