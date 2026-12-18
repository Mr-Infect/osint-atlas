"""Setup script for LAB-08-06."""
from __future__ import annotations
import shutil
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-08-06"
SRC = REPO_ROOT / "08-network-and-infrastructure-osint" / "datasets" / "synthetic_infra" / "ct_logs.json"

def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SRC, WORK_DIR / "ct_logs.json")
    print(f"[OK] LAB-08-06 workspace prepared at {WORK_DIR}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
