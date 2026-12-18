#!/usr/bin/env python3
"""Verification script for LAB-14-01: Converting Raw Evidence & Poor Drafts into Cited Intelligence Reports."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-14-01"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-14-01-evidence-to-professional-report"


def main() -> int:
    audit = json.loads((WORK_DIR / "audit.json").read_text(encoding="utf-8"))
    assert audit["valid"] is True and (WORK_DIR / "brief.md").is_file()
    print(f"[{LAB_ID}] PASS: Citation audit passed & BLUF Markdown report generated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
