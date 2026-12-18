#!/usr/bin/env python3
"""Verification script for CAP-P5-03 Wireless Technical Capstone."""

from __future__ import annotations

import json
from pathlib import Path

CAP_ID = "CAP-P5-03"
REPO_ROOT = Path(__file__).resolve().parents[3]
WORK_DIR = REPO_ROOT / "lab-work" / "capstone-phase-05-wireless-intelligence"


def main() -> int:
    doc = json.loads((WORK_DIR / "cap_p5_03_audit.json").read_text(encoding="utf-8"))
    assert doc["iq_stats"]["sha512_verified"] is True
    assert len(doc["fft_peaks"]) >= 2
    assert "Corp-Guest-Test" in doc["wifi_summary"]["ssid_multi_bssid_collisions"]
    assert len(doc["wifi_summary"]["unique_randomized_local_macs"]) == 3
    assert (WORK_DIR / "cap_p5_03_fft.svg").is_file()
    print(f"[{CAP_ID}] PASS: Verified SigMF SHA-512, FFT carriers, 802.11 collisions & privacy guards.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
