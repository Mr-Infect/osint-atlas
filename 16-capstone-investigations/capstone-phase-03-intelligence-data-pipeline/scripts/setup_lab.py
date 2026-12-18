"""Setup script for CAP-P3-01 (Phase 3 Integrated Mini-Capstone)."""

from __future__ import annotations

import shutil
from pathlib import Path

CAP_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = CAP_DIR.parents[1]
WORK_DIR = REPO_ROOT / "lab-work" / "capstone-phase-03"


def main() -> int:
    fx_dst = WORK_DIR / "fixtures"
    fx_dst.mkdir(parents=True, exist_ok=True)
    for name in ("identities_raw.csv", "social_accounts.json", "social_posts.json", "social_edges.json"):
        shutil.copy2(CAP_DIR / "fixtures" / name, fx_dst / name)
    print(f"[OK] CAP-P3-01 workspace prepared at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
