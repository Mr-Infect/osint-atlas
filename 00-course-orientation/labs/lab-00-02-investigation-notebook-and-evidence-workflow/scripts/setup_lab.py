"""Setup script for Lab 00-02: stages structured investigation notebook and raw fixtures."""

from __future__ import annotations

import shutil
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-00-02"


def main() -> int:
    if WORK_DIR.exists():
        shutil.rmtree(WORK_DIR)
    raw_dir = WORK_DIR / "evidence" / "raw"
    shutil.copytree(LAB_DIR / "fixtures", raw_dir)

    (WORK_DIR / "00-scope.md").write_text(
        "# Scope\n- Case ID: CASE-2026-ATLAS-002\n"
        "- Target: Harborlight Logistics (Fictional / harborlight.example)\n"
        "- Authorization: Offline training fixture.\n",
        encoding="utf-8",
    )
    (WORK_DIR / "01-collection-log.md").write_text(
        "# Collection Log (UTC)\n"
        "- 2026-12-16T07:30:00Z | Staged rdap-harborlight.json and registry-summary.txt\n",
        encoding="utf-8",
    )
    (WORK_DIR / "02-analysis.md").write_text(
        "# Analysis\n"
        "## Observed Facts\n- Domain harborlight.example registered 2024-03-14T11:22:00Z.\n"
        "## Inferences\n- Needs corroboration beyond self-reported domain field.\n",
        encoding="utf-8",
    )
    print(f"Staged Lab 00-02 notebook at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
