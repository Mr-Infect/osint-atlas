"""Automated verification script for LAB-07-06."""

from __future__ import annotations

from pathlib import Path

from osint_atlas.geo_coords import haversine_km_and_bearing, parse_coord_string, wgs84_to_utm
from osint_atlas.geojson_validator import export_geojson_svg, validate_geojson_file

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-07-06"


def main() -> int:
    valid_gj = WORK_DIR / "civic_landmarks.geojson"
    bad_gj = WORK_DIR / "swapped_lat_lon.geojson"
    assert valid_gj.is_file() and bad_gj.is_file(), "Run setup_lab.py first."

    lat = parse_coord_string("47° 37' 13.80\" N")
    lon = parse_coord_string("122° 20' 57.48\" W")
    assert round(lat, 4) == 47.6205 and round(lon, 4) == -122.3493
    utm = wgs84_to_utm(lat, lon)
    assert utm["zone"] == "10N" and utm["epsg"] == "EPSG:32610"
    assert 548500.0 <= float(str(utm["easting_m"])) <= 549500.0

    km, brg = haversine_km_and_bearing(47.6205, -122.3493, 47.6062, -122.3401)
    assert 1.6 <= km <= 1.85 and 140.0 <= brg <= 170.0

    res_ok = validate_geojson_file(valid_gj)
    assert res_ok["valid"] is True
    assert res_ok["points_inside_first_polygon"] == [
        "Seattle Center Public Tower",
        "Civic Waterfront Pier",
    ]

    res_bad = validate_geojson_file(bad_gj)
    assert res_bad["valid"] is False

    svg_p = WORK_DIR / "landmarks.svg"
    export_geojson_svg(valid_gj, svg_p)
    assert "<polygon" in svg_p.read_text(encoding="utf-8")

    print("[PASS] LAB-07-06 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
