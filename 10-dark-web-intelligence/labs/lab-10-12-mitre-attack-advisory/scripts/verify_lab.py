#!/usr/bin/env python3
"""Verification script for LAB-10-12: Threat Advisory Deduplication and ATT&CK Prioritization."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-10-12"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-10-12-mitre-attack-advisory"


def main() -> int:
    res = json.loads((WORK_DIR / "advisory_triage.json").read_text(encoding="utf-8"))
    assert res["dedup"]["duplicates_suppressed"] >= 1, "Must suppress circular duplicate advisory"
    print(f"[{LAB_ID}] PASS: Suppressed {res['dedup']['duplicates_suppressed']} circular advisory duplicate(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
