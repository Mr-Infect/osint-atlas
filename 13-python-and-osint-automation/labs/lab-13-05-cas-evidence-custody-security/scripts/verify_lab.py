#!/usr/bin/env python3
"""Verification script for LAB-13-05: Content-Addressed Evidence Store, Safe Tar & Traversal Guards."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-13-05"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-13-05-cas-evidence-custody-security"


def main() -> int:
    doc = json.loads((WORK_DIR / "cas_check.json").read_text(encoding="utf-8"))
    assert doc["r1"]["deduplicated"] is False and doc["r2"]["deduplicated"] is True
    assert doc["ver"]["integrity_ok"] is True and doc["trav_blocked"] is True
    print(f"[{LAB_ID}] PASS: CAS deduplicated identical bytes cleanly and blocked traversal.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
