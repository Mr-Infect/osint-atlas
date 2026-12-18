#!/usr/bin/env python3
"""Setup script for LAB-11-04: Wardriving Database Skepticism & Mobile AP Geolocation Rejection."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-11-04"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-11-04-public-wireless-wardriving-audit"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    obs = [
        {"bssid": "00:11:22:33:44:55", "ssid": "Corp-Campus-North", "year": 2026, "lat": 51.5001, "lon": -0.1201, "rssi_dbm": -58, "notes": "Verified owned AP"},
        {"bssid": "00:aa:11:22:33:44", "ssid": "MetroShuttle-WiFi", "year": 2026, "lat": 51.5120, "lon": -0.1050, "rssi_dbm": -74, "notes": "Observed 4 km away 20 min later (mobile transit)"},
        {"bssid": "00:bb:22:33:44:55", "ssid": "Old-Cafe-Net", "year": 2017, "lat": 51.4990, "lon": -0.1300, "rssi_dbm": -89, "notes": "Stale & weak edge sighting"},
    ]
    (WORK_DIR / "wigle_sim.json").write_text(json.dumps(obs, indent=2), encoding="utf-8")
    print(f"[{LAB_ID}] Staged synthetic wardriving fixture at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
