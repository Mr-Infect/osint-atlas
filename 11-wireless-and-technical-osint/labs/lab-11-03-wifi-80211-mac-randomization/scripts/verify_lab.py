#!/usr/bin/env python3
"""Verification script for LAB-11-03: IEEE 802.11 PCAP Management Analysis & MAC Randomization Audit."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-11-03"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-11-03-wifi-80211-mac-randomization"


def main() -> int:
    res = json.loads((WORK_DIR / "wifi_audit.json").read_text(encoding="utf-8"))
    assert res["beacon_count"] == 2 and res["probe_request_count"] == 3
    assert len(res["unique_global_macs"]) == 2
    assert len(res["unique_randomized_local_macs"]) == 3
    assert "Corp-Guest-Test" in res["ssid_multi_bssid_collisions"]
    print(f"[{LAB_ID}] PASS: Separated global vs randomized MACs & flagged Corp-Guest-Test collision.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
