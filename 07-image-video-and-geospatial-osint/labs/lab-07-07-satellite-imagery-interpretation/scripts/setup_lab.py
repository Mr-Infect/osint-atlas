"""Setup script for LAB-07-07."""

from __future__ import annotations

import shutil
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
DS_DIR = REPO_ROOT / "07-image-video-and-geospatial-osint" / "datasets" / "synthetic-geo-raster"
WORK_DIR = REPO_ROOT / "lab-work" / "lab-07-07"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(DS_DIR / "sentinel_t1_20250715.json", WORK_DIR / "sentinel_t1.json")
    shutil.copy2(DS_DIR / "sentinel_t2_20260715.json", WORK_DIR / "sentinel_t2.json")
    print(f"[OK] LAB-07-07 workspace prepared at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
