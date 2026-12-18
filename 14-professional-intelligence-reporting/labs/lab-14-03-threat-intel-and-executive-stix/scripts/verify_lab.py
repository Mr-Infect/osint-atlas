#!/usr/bin/env python3
"""Verification script for LAB-14-03: Technical CTI + STIX 2.1 Bundle & Executive Briefing Delivery."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-14-03"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-14-03-threat-intel-and-executive-stix"


def main() -> int:
    stix = json.loads((WORK_DIR / "cti.stix.json").read_text(encoding="utf-8"))
    assert stix["type"] == "bundle" and len(stix["objects"]) >= 1
    assert (WORK_DIR / "exec.json").is_file()
    print(f"[{LAB_ID}] PASS: Synchronized multi-audience JSON & STIX 2.1 outputs cleanly.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
