"""Setup script for LAB-08-08."""
from __future__ import annotations
import shutil
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-08-08"
SRC = REPO_ROOT / "08-network-and-infrastructure-osint" / "datasets" / "synthetic_infra" / "cloud_inventory.json"

def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SRC, WORK_DIR / "cloud_inventory.json")
    print(f"[OK] LAB-08-08 workspace prepared at {WORK_DIR}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
