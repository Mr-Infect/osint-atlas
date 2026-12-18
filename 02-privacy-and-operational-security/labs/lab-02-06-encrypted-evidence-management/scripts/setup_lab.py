"""Setup script for LAB-02-06."""

from __future__ import annotations

import shutil
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-02-06"


def main() -> int:
    if WORK_DIR.exists():
        shutil.rmtree(WORK_DIR)
    shutil.copytree(LAB_DIR / "fixtures", WORK_DIR / "evidence")
    (WORK_DIR / "restored").mkdir(parents=True, exist_ok=True)
    print(f"Staged LAB-02-06 at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
