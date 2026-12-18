#!/usr/bin/env python3
"""Setup script for CAP-P5-03 Wireless Technical Capstone."""

from __future__ import annotations

import json
from pathlib import Path

from osint_atlas.fft_spectrum_analyzer import compute_spectrum, export_spectrum_svg
from osint_atlas.iq_sigmf_analyzer import analyze_sigmf, read_sigmf_iq
from osint_atlas.wireless_pcap_analyzer import analyze_wireless_pcap

CAP_ID = "CAP-P5-03"
REPO_ROOT = Path(__file__).resolve().parents[3]
WORK_DIR = REPO_ROOT / "lab-work" / "capstone-phase-05-wireless-intelligence"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    meta_path = REPO_ROOT / "11-wireless-and-technical-osint" / "datasets" / "synth_ism_433mhz.sigmf-meta"
    pcap_path = REPO_ROOT / "11-wireless-and-technical-osint" / "datasets" / "synth_80211_capture.pcap"
    iq_stats = analyze_sigmf(meta_path)
    _, samples = read_sigmf_iq(meta_path)
    fft = compute_spectrum(samples, sample_rate_hz=1_024_000.0, center_freq_hz=433_920_000.0, fft_size=1024)
    export_spectrum_svg(fft, WORK_DIR / "cap_p5_03_fft.svg")
    wifi = analyze_wireless_pcap(pcap_path)
    out = {
        "iq_stats": iq_stats,
        "fft_peaks": fft["peaks"],
        "wifi_summary": wifi,
        "mobile_ap_excluded": "MetroShuttle-WiFi",
    }
    (WORK_DIR / "cap_p5_03_audit.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"[{CAP_ID}] Staged Wireless Capstone audit artifacts at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
