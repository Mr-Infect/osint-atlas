"""Setup script for LAB-04-01."""

from __future__ import annotations

import shutil
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-04-01"


def main() -> int:
    if WORK_DIR.exists():
        shutil.rmtree(WORK_DIR)
    WORK_DIR.mkdir(parents=True)
    print(f"Staged LAB-04-01 workspace at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
