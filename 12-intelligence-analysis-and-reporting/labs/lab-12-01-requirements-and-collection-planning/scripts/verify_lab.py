#!/usr/bin/env python3
"""Verification script for LAB-12-01: Priority Intelligence Requirements & Collection Planning."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-12-01"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-12-01-requirements-and-collection-planning"


def main() -> int:
    p = json.loads((WORK_DIR / "collection_plan.json").read_text(encoding="utf-8"))
    auth_eeis = [e for e in p["eeis"] if e["authorized"]]
    blocked = [e for e in p["eeis"] if not e["authorized"]]
    assert len(auth_eeis) == 2 and len(blocked) == 1
    assert len(p["identified_gaps"]) >= 1
    print(f"[{LAB_ID}] PASS: Validated authorized PIR/EEI scoping and explicit telemetry gap disclosure.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
