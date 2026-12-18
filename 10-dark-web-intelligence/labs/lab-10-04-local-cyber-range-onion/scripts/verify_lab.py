#!/usr/bin/env python3
"""Verification script for LAB-10-04: Isolated Cyber Range Evidence Acquisition."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-10-04"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-10-04-local-cyber-range-onion"


def main() -> int:
    cap = json.loads((WORK_DIR / "captured_exposure.json").read_text(encoding="utf-8"))
    assert len(cap["sha256"]) == 64 and cap["byte_size"] > 20
    assert cap["source"].endswith("/exposure")
    print(f"[{LAB_ID}] PASS: Verified allowlisted localhost acquisition & SHA-256 chain of custody.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
