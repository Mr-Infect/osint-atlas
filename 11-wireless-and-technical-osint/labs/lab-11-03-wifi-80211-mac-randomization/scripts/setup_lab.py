#!/usr/bin/env python3
"""Setup script for LAB-11-03: IEEE 802.11 PCAP Management Analysis & MAC Randomization Audit."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-11-03"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-11-03-wifi-80211-mac-randomization"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    from osint_atlas.wireless_pcap_analyzer import analyze_wireless_pcap
    res = analyze_wireless_pcap(REPO_ROOT / "11-wireless-and-technical-osint" / "datasets" / "synth_80211_capture.pcap")
    (WORK_DIR / "wifi_audit.json").write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(f"[{LAB_ID}] Parsed synthetic 802.11 PCAP into {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
