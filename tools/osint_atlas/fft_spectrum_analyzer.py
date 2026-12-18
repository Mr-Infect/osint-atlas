"""Pure-Python complex radix-2 FFT spectrum analyzer and SVG exporter (`Local processing`).

Zero required external dependencies: computes Hann-windowed centered complex FFTs in
stdlib math/cmath, detects spectral peaks above noise floor, and renders clean SVG charts.
MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import cmath
import json
import math
import statistics
import sys
from collections.abc import Sequence
from pathlib import Path

from osint_atlas.iq_sigmf_analyzer import read_sigmf_iq
from osint_atlas.logging_utils import configure_logging


def _fft_radix2(x: list[complex]) -> list[complex]:
    """Recursive Cooley-Tukey radix-2 complex FFT (input length must be a power of 2)."""
    n = len(x)
    if n <= 1:
        return x
    if n & (n - 1) != 0:
        raise ValueError(f"FFT length must be a power of two; received {n}.")
    even = _fft_radix2(x[0::2])
    odd = _fft_radix2(x[1::2])
    out: list[complex] = [0j] * n
    half = n // 2
    for k in range(half):
        twiddle = cmath.exp(-2j * math.pi * k / n) * odd[k]
        out[k] = even[k] + twiddle
        out[k + half] = even[k] - twiddle
    return out


def compute_spectrum(
    samples: list[complex],
    *,
    sample_rate_hz: float,
    center_freq_hz: float = 0.0,
    fft_size: int = 1024,
    prominence_db: float = 12.0,
) -> dict[str, object]:
    """Compute centered Hann-windowed FFT power spectrum in dBFS and detect signals."""
    if fft_size <= 0 or (fft_size & (fft_size - 1)) != 0:
        raise ValueError(f"fft_size must be a positive power of 2; got {fft_size}.")
    seg = list(samples[:fft_size])
    if len(seg) < fft_size:
        seg.extend([0j] * (fft_size - len(seg)))

    # Apply Hann window (sum of weights normalizes coherent gain)
    window = [0.5 * (1.0 - math.cos(2.0 * math.pi * i / (fft_size - 1))) for i in range(fft_size)]
    win_sum = sum(window) or float(fft_size)
    windowed = [seg[i] * window[i] for i in range(fft_size)]

    raw_bins = _fft_radix2(windowed)
    # Center DC: fftshift
    half = fft_size // 2
    shifted = raw_bins[half:] + raw_bins[:half]

    freqs_hz: list[float] = []
    mag_db: list[float] = []
    for idx, val in enumerate(shifted):
        offset = (idx - half) * (sample_rate_hz / fft_size)
        freqs_hz.append(round(center_freq_hz + offset, 2))
        amp = (abs(val) * 2.0) / win_sum
        mag_db.append(round(20.0 * math.log10(max(amp, 1e-12)), 2))

    noise_floor_db = round(statistics.median(mag_db), 2)
    threshold_db = noise_floor_db + prominence_db
    peaks: list[dict[str, float]] = []
    for i in range(1, len(mag_db) - 1):
        if mag_db[i] >= threshold_db and mag_db[i] >= mag_db[i - 1] and mag_db[i] >= mag_db[i + 1]:
            peaks.append(
                {
                    "frequency_hz": freqs_hz[i],
                    "offset_hz": round(freqs_hz[i] - center_freq_hz, 2),
                    "power_dbfs": mag_db[i],
                    "snr_db": round(mag_db[i] - noise_floor_db, 2),
                }
            )
    peaks.sort(key=lambda p: p["power_dbfs"], reverse=True)

    return {
        "fft_size": fft_size,
        "rbw_hz": round(sample_rate_hz / fft_size, 2),
        "noise_floor_dbfs": noise_floor_db,
        "peaks": peaks[:16],
        "bins_freq_hz": freqs_hz,
        "bins_power_dbfs": mag_db,
    }


def export_spectrum_svg(spec: dict[str, object], out_svg: Path) -> None:
    """Render an offline standalone SVG spectrum plot from `compute_spectrum` output."""
    freqs = spec["bins_freq_hz"]
    pwr = spec["bins_power_dbfs"]
    if not isinstance(freqs, list) or not isinstance(pwr, list) or not freqs:
        raise ValueError("Spectrum dictionary lacks plot data.")
    w, h = 840, 320
    pad_l, pad_r, pad_t, pad_b = 55, 20, 30, 45
    pw = w - pad_l - pad_r
    ph = h - pad_t - pad_b
    min_db, max_db = -95.0, 5.0
    pts: list[str] = []
    n = len(pwr)
    for idx, val_o in enumerate(pwr):
        val = max(min_db, min(max_db, float(str(val_o))))
        x = pad_l + (idx / max(n - 1, 1)) * pw
        y = pad_t + ((max_db - val) / (max_db - min_db)) * ph
        pts.append(f"{x:.1f},{y:.1f}")

    polyline = " ".join(pts)
    nf = float(str(spec["noise_floor_dbfs"]))
    nf_y = pad_t + ((max_db - max(min_db, min(max_db, nf))) / (max_db - min_db)) * ph
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        'width="840" height="320" font-family="sans-serif">\n'
        '  <rect width="100%" height="100%" fill="#0f172a"/>\n'
        '  <text x="55" y="20" fill="#e2e8f0" font-size="13" font-weight="bold">'
        f"RF Power Spectrum (FFT={spec['fft_size']}, RBW={spec['rbw_hz']} Hz, "
        f"Median Noise={nf} dBFS)</text>\n"
        f'  <rect x="{pad_l}" y="{pad_t}" width="{pw}" height="{ph}" '
        'fill="#1e293b" stroke="#475569"/>\n'
        f'  <line x1="{pad_l}" y1="{nf_y:.1f}" x2="{pad_l + pw}" y2="{nf_y:.1f}" '
        'stroke="#f59e0b" stroke-dasharray="4 4" stroke-width="1.2"/>\n'
        f'  <polyline fill="none" stroke="#38bdf8" stroke-width="1.5" points="{polyline}"/>\n'
        f'  <text x="{pad_l}" y="{h - 14}" fill="#94a3b8" font-size="11">'
        "Centered Baseband Frequency Span (-Fs/2 to +Fs/2)</text>\n"
        "</svg>\n"
    )
    out_svg.parent.mkdir(parents=True, exist_ok=True)
    out_svg.write_text(svg, encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-fft."""
    p = argparse.ArgumentParser(
        prog="osint-fft",
        description="Compute Hann-windowed FFT power spectra and SVG plots from SigMF IQ data.",
    )
    p.add_argument("meta_file", help="Path to .sigmf-meta sidecar file")
    p.add_argument("--fft-size", type=int, default=1024, help="Power-of-two FFT bins")
    p.add_argument("--svg", default=None, help="Optional SVG output path for spectrum plot")
    p.add_argument("-o", "--output", default=None, help="Optional JSON summary output path")
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-fft."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        meta, samples = read_sigmf_iq(
            Path(args.meta_file), max_samples=max(int(args.fft_size), 4096)
        )
        glob = meta["global"]
        caps = meta["captures"]
        fs = (
            float(str(glob.get("core:sample_rate", 1_000_000.0)))
            if isinstance(glob, dict)
            else 1_000_000.0
        )
        fc = (
            float(str(caps[0].get("core:frequency", 0.0)))
            if isinstance(caps, list) and caps and isinstance(caps[0], dict)
            else 0.0
        )
        spec = compute_spectrum(
            samples, sample_rate_hz=fs, center_freq_hz=fc, fft_size=int(args.fft_size)
        )
        if args.svg:
            export_spectrum_svg(spec, Path(args.svg))
        summary = {k: v for k, v in spec.items() if not k.startswith("bins_")}
        out = json.dumps(summary, indent=2)
        if args.output:
            Path(args.output).write_text(out + "\n", encoding="utf-8")
        else:
            print(out)
        return 0
    except (OSError, ValueError) as exc:
        logger.error("FFT analysis failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
