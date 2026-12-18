"""Setup script for LAB-05-03."""

from __future__ import annotations

import shutil
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-05-03"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(LAB_DIR / "fixtures" / "authenticity_case.json", WORK_DIR / "authenticity_case.json")
    print(f"[OK] LAB-05-03 workspace prepared at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
