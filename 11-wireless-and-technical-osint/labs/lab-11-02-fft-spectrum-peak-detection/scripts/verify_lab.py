#!/usr/bin/env python3
"""Verification script for LAB-11-02: Hann-Windowed Complex FFT Spectrum & Carrier Peak Detection."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-11-02"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-11-02-fft-spectrum-peak-detection"


def main() -> int:
    res = json.loads((WORK_DIR / "fft_peaks.json").read_text(encoding="utf-8"))
    offsets = [float(p["offset_hz"]) for p in res["peaks"]]
    assert any(abs(o - 125_000.0) <= 2000.0 for o in offsets), f"Missing +125 kHz carrier in {offsets}"
    assert any(abs(o + 240_000.0) <= 2000.0 for o in offsets), f"Missing -240 kHz carrier in {offsets}"
    assert (WORK_DIR / "lab1102_spectrum.svg").is_file() and (WORK_DIR / "lab1102_spectrum.svg").stat().st_size > 300
    print(f"[{LAB_ID}] PASS: Isolated +125 kHz & -240 kHz carriers and generated SVG spectrum.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
