"""Setup script for LAB-08-02."""
from __future__ import annotations
import shutil
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-08-02"
SRC = REPO_ROOT / "08-network-and-infrastructure-osint" / "datasets" / "synthetic_infra" / "dns_records.json"

def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SRC, WORK_DIR / "dns_zone.json")
    print(f"[OK] LAB-08-02 workspace prepared at {WORK_DIR}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
