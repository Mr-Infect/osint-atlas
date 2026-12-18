#!/usr/bin/env python3
"""Verification script for LAB-11-04: Wardriving Database Skepticism & Mobile AP Geolocation Rejection."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-11-04"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-11-04-public-wireless-wardriving-audit"


def main() -> int:
    obs = json.loads((WORK_DIR / "wigle_sim.json").read_text(encoding="utf-8"))
    stationary_reliable = [r for r in obs if r["year"] >= 2024 and r["rssi_dbm"] >= -75 and "mobile" not in r["notes"].lower()]
    assert len(stationary_reliable) == 1 and stationary_reliable[0]["ssid"] == "Corp-Campus-North"
    print(f"[{LAB_ID}] PASS: Rejected mobile transit AP & stale weak 2017 record reliably.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
