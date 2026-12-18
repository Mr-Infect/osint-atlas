"""Automated verification script for LAB-07-07."""

from __future__ import annotations

import json
from pathlib import Path

from osint_atlas.raster_analyzer import compare_raster_dates, compute_ndvi_grid, export_ndvi_svg

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-07-07"


def main() -> int:
    t1 = WORK_DIR / "sentinel_t1.json"
    t2 = WORK_DIR / "sentinel_t2.json"
    assert t1.is_file() and t2.is_file(), "Run setup_lab.py first."

    d1 = json.loads(t1.read_text(encoding="utf-8"))
    ndvi1 = compute_ndvi_grid(d1["red"], d1["nir"], d1.get("cloud_mask"))
    assert ndvi1["valid_pixels"] == 34  # 36 total minus 2 cloud-masked cells
    assert ndvi1["land_cover_counts"]["cloud_masked"] == 2  # type: ignore[index]

    diff = compare_raster_dates(t1, t2, drop_threshold=-0.25)
    assert diff["significant_ndvi_drop_pixels"] == 10
    assert float(str(diff["mean_delta_ndvi"])) < -0.15

    svg_p = WORK_DIR / "t1_ndvi.svg"
    export_ndvi_svg(ndvi1, svg_p)
    assert "<rect" in svg_p.read_text(encoding="utf-8")
    (WORK_DIR / "change-summary.json").write_text(json.dumps(diff, indent=2), encoding="utf-8")

    print("[PASS] LAB-07-07 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
