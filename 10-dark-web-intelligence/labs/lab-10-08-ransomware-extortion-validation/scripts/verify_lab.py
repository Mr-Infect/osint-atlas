#!/usr/bin/env python3
"""Verification script for LAB-10-08: Ransomware Extortion Validation and Recycled Breach Detection."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-10-08"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-10-08-ransomware-extortion-validation"


def main() -> int:
    claim = json.loads((WORK_DIR / "extortion_claim.json").read_text(encoding="utf-8"))
    recycled = claim["sample_file_sha256"] in claim["known_legacy_breach_hashes"]
    assert recycled, "Expected recycled hash collision against 2021 baseline"
    print(f"[{LAB_ID}] PASS: Confirmed extortion claim re-uses a documented 2021 legacy hash.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
