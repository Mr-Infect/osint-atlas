#!/usr/bin/env python3
"""Setup script for LAB-11-02: Hann-Windowed Complex FFT Spectrum & Carrier Peak Detection."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-11-02"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-11-02-fft-spectrum-peak-detection"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    from osint_atlas.iq_sigmf_analyzer import read_sigmf_iq
    from osint_atlas.fft_spectrum_analyzer import compute_spectrum, export_spectrum_svg
    meta, samples = read_sigmf_iq(REPO_ROOT / "11-wireless-and-technical-osint" / "datasets" / "synth_ism_433mhz.sigmf-meta")
    spec = compute_spectrum(samples, sample_rate_hz=1_024_000.0, center_freq_hz=433_920_000.0, fft_size=1024)
    export_spectrum_svg(spec, WORK_DIR / "lab1102_spectrum.svg")
    summary = {k: v for k, v in spec.items() if not k.startswith("bins_")}
    (WORK_DIR / "fft_peaks.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"[{LAB_ID}] Computed FFT & exported SVG at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
