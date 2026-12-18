"""Setup script for Lab 01-01."""

from __future__ import annotations

import shutil
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-01-01"


def main() -> int:
    if WORK_DIR.exists():
        shutil.rmtree(WORK_DIR)
    shutil.copytree(LAB_DIR / "fixtures", WORK_DIR)
    print(f"Staged Lab 01-01 fixtures at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
