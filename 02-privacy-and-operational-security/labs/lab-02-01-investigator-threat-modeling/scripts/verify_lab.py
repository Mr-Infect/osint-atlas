"""Automated verification script for LAB-02-01."""

from __future__ import annotations

import json
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-02-01"


def main() -> int:
    scenario = json.loads((WORK_DIR / "scenario.json").read_text(encoding="utf-8"))
    checklist_path = WORK_DIR / "opsec-checklist.md"
    assert checklist_path.is_file(), "Missing opsec-checklist.md; run osint-opsec first."
    text = checklist_path.read_text(encoding="utf-8")
    assert scenario["case_id"] in text
    assert "Tier 2" in text
    assert "--network=none" in text
    assert "osint-redact" in text
    print("[PASS] LAB-02-01 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
