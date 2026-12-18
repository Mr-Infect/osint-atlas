"""Setup script for LAB-07-06: GIS coordinate conversions & GeoJSON fixtures."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
DS_DIR = REPO_ROOT / "07-image-video-and-geospatial-osint" / "datasets" / "synthetic-geo-raster"
WORK_DIR = REPO_ROOT / "lab-work" / "lab-07-06"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(DS_DIR / "civic_landmarks.geojson", WORK_DIR / "civic_landmarks.geojson")
    broken = {
        "type": "FeatureCollection",
        "features": [
            {
                "type": "Feature",
                "properties": {"id": "BROKEN-SWAP"},
                "geometry": {"type": "Point", "coordinates": [47.6205, -122.3493]},
            }
        ],
    }
    (WORK_DIR / "swapped_lat_lon.geojson").write_text(json.dumps(broken, indent=2), encoding="utf-8")
    print(f"[OK] LAB-07-06 workspace prepared at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
