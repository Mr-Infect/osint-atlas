"""Multispectral satellite raster NDVI computation & multi-date change comparison utility.

Reads lightweight JSON/CSV raster grids (`red` B4 and `nir` B8 matrices + optional
`cloud_mask`), computes float NDVI avoiding uint16 underflow, classifies land cover,
and measures `Delta NDVI` environmental shifts cleanly on low-RAM laptops.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import statistics
import sys
from collections import Counter
from collections.abc import Sequence
from pathlib import Path

from osint_atlas.logging_utils import configure_logging


def compute_ndvi_grid(
    red: list[list[float]],
    nir: list[list[float]],
    cloud_mask: list[list[int]] | None = None,
) -> dict[str, object]:
    """Compute float NDVI grid, land-cover class counts, and mean non-cloud NDVI."""
    rows = len(red)
    cols = len(red[0]) if rows else 0
    ndvi_grid: list[list[float | None]] = []
    valid_vals: list[float] = []
    classes: Counter[str] = Counter()

    for r in range(rows):
        row_out: list[float | None] = []
        for c in range(cols):
            if cloud_mask is not None and cloud_mask[r][c] != 0:
                row_out.append(None)
                classes["cloud_masked"] += 1
                continue
            r_v = float(red[r][c])
            n_v = float(nir[r][c])
            denom = n_v + r_v
            ndvi = ((n_v - r_v) / denom) if denom > 1e-9 else 0.0
            ndvi_r = round(ndvi, 4)
            row_out.append(ndvi_r)
            valid_vals.append(ndvi_r)
            if ndvi_r < 0.0:
                classes["water_or_snow"] += 1
            elif ndvi_r < 0.2:
                classes["bare_or_urban"] += 1
            elif ndvi_r < 0.45:
                classes["sparse_vegetation"] += 1
            else:
                classes["dense_vegetation"] += 1
        ndvi_grid.append(row_out)

    mean_ndvi = round(statistics.fmean(valid_vals), 4) if valid_vals else 0.0
    return {
        "rows": rows,
        "cols": cols,
        "valid_pixels": len(valid_vals),
        "mean_ndvi": mean_ndvi,
        "land_cover_counts": dict(classes),
        "ndvi_grid": ndvi_grid,
    }


def compare_raster_dates(
    t1_json: Path, t2_json: Path, drop_threshold: float = -0.25
) -> dict[str, object]:
    """Compare two multispectral raster JSON fixtures (`red`, `nir`, optional `cloud_mask`)."""
    d1 = json.loads(t1_json.read_text(encoding="utf-8"))
    d2 = json.loads(t2_json.read_text(encoding="utf-8"))
    res1 = compute_ndvi_grid(d1["red"], d1["nir"], d1.get("cloud_mask"))
    res2 = compute_ndvi_grid(d2["red"], d2["nir"], d2.get("cloud_mask"))

    g1 = res1["ndvi_grid"]
    g2 = res2["ndvi_grid"]
    assert isinstance(g1, list) and isinstance(g2, list)

    deltas: list[float] = []
    veg_loss_cells = 0
    veg_gain_cells = 0
    for r in range(len(g1)):
        for c in range(len(g1[r])):
            v1, v2 = g1[r][c], g2[r][c]
            if v1 is None or v2 is None:
                continue
            delta = v2 - v1
            deltas.append(delta)
            if delta <= drop_threshold:
                veg_loss_cells += 1
            elif delta >= abs(drop_threshold):
                veg_gain_cells += 1

    return {
        "t1_date": d1.get("acquisition_utc", "unknown"),
        "t2_date": d2.get("acquisition_utc", "unknown"),
        "t1_mean_ndvi": res1["mean_ndvi"],
        "t2_mean_ndvi": res2["mean_ndvi"],
        "mean_delta_ndvi": round(statistics.fmean(deltas), 4) if deltas else 0.0,
        "significant_ndvi_drop_pixels": veg_loss_cells,
        "significant_ndvi_gain_pixels": veg_gain_cells,
        "t1_land_cover": res1["land_cover_counts"],
        "t2_land_cover": res2["land_cover_counts"],
        "caveat": (
            "Confirm anniversary season dates and cloud-shadow masks visually before attribution."
        ),
    }


def export_ndvi_svg(ndvi_res: dict[str, object], svg_out: Path) -> None:
    """Render NDVI heatmap grid cleanly as standalone SVG."""
    grid = ndvi_res["ndvi_grid"]
    assert isinstance(grid, list) and grid
    rows, cols = len(grid), len(grid[0])
    cell = 28
    w, h = cols * cell + 20, rows * cell + 45
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">',
        f'<rect width="{w}" height="{h}" fill="#0f172a"/>',
        f'<text x="{w // 2}" y="22" fill="#f8fafc" font-size="12" font-family="DejaVu Sans, Arial" '
        'text-anchor="middle">NDVI Classification Grid</text>',
    ]
    for r, row in enumerate(grid):
        for c, val in enumerate(row):
            if val is None:
                col = "#94a3b8"
            elif val < 0.0:
                col = "#0284c7"
            elif val < 0.2:
                col = "#d97706"
            elif val < 0.45:
                col = "#84cc16"
            else:
                col = "#15803d"
            lines.append(
                f'<rect x="{10 + c * cell}" y="{32 + r * cell}" width="{cell - 1}" '
                f'height="{cell - 1}" fill="{col}"/>'
            )
    lines.append("</svg>")
    svg_out.parent.mkdir(parents=True, exist_ok=True)
    svg_out.write_text("\n".join(lines), encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-raster."""
    parser = argparse.ArgumentParser(
        prog="osint-raster",
        description="Compute multispectral NDVI grids and multi-date environmental Delta NDVI.",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)
    single = sub.add_parser("ndvi", help="Compute NDVI & land cover from raster JSON")
    single.add_argument("raster_json", type=Path)
    single.add_argument("--svg", type=Path, default=None)

    cmp_p = sub.add_parser("compare", help="Compare two raster acquisition dates")
    cmp_p.add_argument("t1_json", type=Path)
    cmp_p.add_argument("t2_json", type=Path)
    cmp_p.add_argument("--drop-threshold", type=float, default=-0.25)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-raster."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        if args.cmd == "ndvi":
            raw = json.loads(args.raster_json.read_text(encoding="utf-8"))
            out = compute_ndvi_grid(raw["red"], raw["nir"], raw.get("cloud_mask"))
            if args.svg is not None:
                export_ndvi_svg(out, args.svg)
            out_print = {k: v for k, v in out.items() if k != "ndvi_grid"}
        else:
            out_print = compare_raster_dates(
                args.t1_json, args.t2_json, drop_threshold=args.drop_threshold
            )
        print(json.dumps(out_print, indent=2))
        return 0
    except (FileNotFoundError, KeyError, ValueError, OSError, json.JSONDecodeError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
