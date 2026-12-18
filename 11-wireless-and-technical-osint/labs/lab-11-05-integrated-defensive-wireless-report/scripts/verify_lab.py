#!/usr/bin/env python3
"""Verification script for LAB-11-05: Integrated Defensive Wireless Audit & Admiralty Reporting."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-11-05"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-11-05-integrated-defensive-wireless-report"


def main() -> int:
    rep = json.loads((WORK_DIR / "wireless_defensive_report.json").read_text(encoding="utf-8"))
    assert rep["ism_carriers_detected"] >= 2 and "Corp-Guest-Test" in rep["twin_ssids"]
    assert rep["admiralty_grade"] == "A2" and len(rep["limitations"]) >= 2
    print(f"[{LAB_ID}] PASS: Verified integrated RF + 802.11 defensive audit & limitations.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
