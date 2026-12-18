"""Setup script for LAB-09-04."""
from __future__ import annotations
import shutil
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-09-04"
SRC_DIR = REPO_ROOT / "09-business-and-corporate-intelligence" / "datasets"

def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    for fn in ['synthetic_corporates.json', 'synthetic_ownership.json', 'synthetic_financials.json', 'synthetic_sanctions.json', 'synthetic_procurement.json']:
        shutil.copy2(SRC_DIR / fn, WORK_DIR / fn)
    print(f"[OK] LAB-09-04 workspace prepared at {WORK_DIR}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
