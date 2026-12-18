#!/usr/bin/env python3
"""Setup script for LAB-10-08: Ransomware Extortion Validation and Recycled Breach Detection."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-10-08"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-10-08-ransomware-extortion-validation"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    claim = {
        "victim": "Riverwatch Municipal Services (Example)",
        "claimed_date_utc": "2026-08-01T10:00:00Z",
        "sample_file_sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
        "sample_record_timestamps": ["2021-03-14T08:11:00Z", "2021-05-02T19:40:00Z"],
        "known_legacy_breach_hashes": {"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa": "2021-legacy-vendor-dump"},
    }
    (WORK_DIR / "extortion_claim.json").write_text(json.dumps(claim, indent=2), encoding="utf-8")
    print(f"[{LAB_ID}] Created synthetic extortion verification packet at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
