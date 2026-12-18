#!/usr/bin/env python3
"""Setup script for LAB-11-05: Integrated Defensive Wireless Audit & Admiralty Reporting."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-11-05"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-11-05-integrated-defensive-wireless-report"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    from osint_atlas.iq_sigmf_analyzer import read_sigmf_iq
    from osint_atlas.fft_spectrum_analyzer import compute_spectrum
    from osint_atlas.wireless_pcap_analyzer import analyze_wireless_pcap
    _, samples = read_sigmf_iq(REPO_ROOT / "11-wireless-and-technical-osint" / "datasets" / "synth_ism_433mhz.sigmf-meta")
    fft_res = compute_spectrum(samples, sample_rate_hz=1_024_000.0, center_freq_hz=433_920_000.0, fft_size=1024)
    wifi_res = analyze_wireless_pcap(REPO_ROOT / "11-wireless-and-technical-osint" / "datasets" / "synth_80211_capture.pcap")
    report = {
        "audit_scope": "Authorized Offline Enterprise RF & 802.11 Baseline",
        "ism_carriers_detected": len(fft_res["peaks"]),
        "twin_ssids": list(wifi_res["ssid_multi_bssid_collisions"].keys()),
        "randomized_mac_caveat": wifi_res["privacy_warning"],
        "admiralty_grade": "A2",
        "limitations": ["No live transmission permitted", "No real individual attribution from MAC or RSSI"],
    }
    (WORK_DIR / "wireless_defensive_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"[{LAB_ID}] Compiled integrated defensive wireless report at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
