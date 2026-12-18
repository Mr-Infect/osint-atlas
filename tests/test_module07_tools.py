"""Unit and integration tests for Module 07 Python utilities."""

from __future__ import annotations

import json
import math
import struct
import zlib
from pathlib import Path

from osint_atlas.geo_coords import (
    dd_to_dms,
    dms_to_dd,
    haversine_km_and_bearing,
    wgs84_to_utm,
    wgs84_to_web_mercator,
)
from osint_atlas.geo_coords import main as coord_main
from osint_atlas.geojson_validator import main as geojson_main
from osint_atlas.geojson_validator import point_in_polygon, validate_geojson_file
from osint_atlas.image_dup_detector import compare_image_directory
from osint_atlas.image_metadata import inspect_image_metadata
from osint_atlas.ocr_pipeline import compute_cer_wer
from osint_atlas.perceptual_hash import hamming_distance, hash_image_file
from osint_atlas.perceptual_hash import main as phash_main
from osint_atlas.raster_analyzer import compute_ndvi_grid, export_ndvi_svg


def _png_chunk(ctype: bytes, data: bytes) -> bytes:
    crc = zlib.crc32(ctype + data) & 0xFFFFFFFF
    return struct.pack(">I", len(data)) + ctype + data + struct.pack(">I", crc)


def _write_rgb_png(path: Path, width: int = 32, height: int = 32, invert: bool = False) -> None:
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    raw_rows = bytearray()
    for y in range(height):
        raw_rows.append(0)  # filter type 0
        for x in range(width):
            val = int((x + y) * 255 / (width + height))
            if invert:
                val = 255 - val
            raw_rows.extend((val, (val + 40) % 256, 200 if x < width // 2 else 30))
    idat = zlib.compress(bytes(raw_rows))
    data = (
        b"\x89PNG\r\n\x1a\n"
        + _png_chunk(b"IHDR", ihdr)
        + _png_chunk(b"tEXt", b"Software\x00OSINT-ATLAS Test")
        + _png_chunk(b"IDAT", idat)
        + _png_chunk(b"IEND", b"")
    )
    path.write_bytes(data)


def _write_palette_png(path: Path, width: int = 16, height: int = 16) -> None:
    """Create color_type=3 indexed palette PNG to verify PLTE decoding support."""
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 3, 0, 0, 0)
    plte = bytes([10, 20, 30, 220, 230, 240])
    raw_rows = bytearray()
    for y in range(height):
        raw_rows.append(0)
        for x in range(width):
            raw_rows.append(1 if (x + y) % 2 == 0 else 0)
    idat = zlib.compress(bytes(raw_rows))
    data = (
        b"\x89PNG\r\n\x1a\n"
        + _png_chunk(b"IHDR", ihdr)
        + _png_chunk(b"PLTE", plte)
        + _png_chunk(b"IDAT", idat)
        + _png_chunk(b"IEND", b"")
    )
    path.write_bytes(data)


def test_geo_coordinates_utm_mercator_and_haversine(tmp_path: Path) -> None:
    assert abs(dms_to_dd(45, 30, 36, "S") + 45.51) < 1e-6
    assert dd_to_dms(45.51, is_lat=True).startswith("45° 30' 36.00\" N")

    nyc = wgs84_to_utm(40.7128, -74.0060)
    assert nyc["zone"] == "18N"
    assert nyc["epsg"] == "EPSG:32618"

    sydney = wgs84_to_utm(-33.8688, 151.2093)
    assert sydney["zone"] == "56S"
    assert sydney["epsg"] == "EPSG:32756"

    _, ym = wgs84_to_web_mercator(60.0, 0.0)
    assert ym > 8_390_000.0

    dist_km, bearing = haversine_km_and_bearing(51.5074, -0.1278, 48.8566, 2.3522)
    assert 335.0 < dist_km < 350.0
    assert 140.0 < bearing < 160.0

    assert coord_main(["convert", "40.7128", "-74.0060"]) == 0
    assert coord_main(["distance", "51.5074", "-0.1278", "48.8566", "2.3522"]) == 0
    assert coord_main(["shadow", "4.0", "4.0"]) == 0


def test_perceptual_hashing_metadata_and_dedup(tmp_path: Path) -> None:
    img_a = tmp_path / "a.png"
    img_b = tmp_path / "b_copy.png"
    img_inv = tmp_path / "inv.png"
    img_plte = tmp_path / "pal.png"

    _write_rgb_png(img_a, invert=False)
    img_b.write_bytes(img_a.read_bytes())
    _write_rgb_png(img_inv, invert=True)
    _write_palette_png(img_plte)

    meta = inspect_image_metadata(img_a)
    assert meta.detected_format == "PNG"
    assert meta.width == 32 and meta.height == 32
    assert meta.text_chunks.get("Software") == "OSINT-ATLAS Test"

    ha = hash_image_file(img_a)
    hb = hash_image_file(img_b)
    hi = hash_image_file(img_inv)
    hp = hash_image_file(img_plte)

    assert len(ha.phash_hex) == 16 and len(hp.phash_hex) == 16
    assert hamming_distance(ha.phash_hex, hb.phash_hex) == 0
    assert hamming_distance(ha.phash_hex, hi.phash_hex) > 8

    rep = compare_image_directory(tmp_path, max_hamming=8)
    assert rep["files_hashed"] == 4
    pairs = rep["matched_pairs"]
    assert isinstance(pairs, list)
    exact_pairs = [p for p in pairs if p["exact_sha256"]]
    assert len(exact_pairs) >= 1

    assert phash_main([str(img_plte), "--json"]) == 0


def test_ocr_cer_wer_calculation() -> None:
    res = compute_cer_wer("PORT-42", "P0RT-42")
    assert math.isclose(res.cer, 1.0 / 7.0, abs_tol=1e-4)
    assert math.isclose(res.wer, 1.0, abs_tol=1e-4)


def test_geojson_validation_and_ndvi_grid(tmp_path: Path) -> None:
    ring = [[0.0, 0.0], [10.0, 0.0], [10.0, 10.0], [0.0, 10.0], [0.0, 0.0]]
    assert point_in_polygon(5.0, 5.0, ring) is True
    assert point_in_polygon(15.0, 5.0, ring) is False

    gj_path = tmp_path / "sample.geojson"
    gj_path.write_text(
        json.dumps(
            {
                "type": "FeatureCollection",
                "features": [
                    {
                        "type": "Feature",
                        "properties": {"name": "Zone-A"},
                        "geometry": {"type": "Polygon", "coordinates": [ring]},
                    },
                    {
                        "type": "Feature",
                        "properties": {"name": "Site-1"},
                        "geometry": {"type": "Point", "coordinates": [5.0, 5.0]},
                    },
                ],
            }
        ),
        encoding="utf-8",
    )
    val = validate_geojson_file(gj_path)
    assert val["valid"] is True
    inside = val["points_inside_first_polygon"]
    assert isinstance(inside, list)
    assert "Site-1" in inside
    svg_gj = tmp_path / "map.svg"
    assert geojson_main([str(gj_path), "--svg", str(svg_gj)]) == 0
    assert "<svg" in svg_gj.read_text(encoding="utf-8")

    ndvi = compute_ndvi_grid(
        red=[[0.12, 0.30], [0.40, 0.12]],
        nir=[[0.72, 0.05], [0.40, 0.72]],
        cloud_mask=[[0, 0], [0, 1]],
    )
    assert ndvi["valid_pixels"] == 3
    grid = ndvi["ndvi_grid"]
    assert isinstance(grid, list) and isinstance(grid[0], list)
    assert isinstance(grid[0][0], float)
    assert math.isclose(grid[0][0], 0.7143, abs_tol=1e-4)
    counts = ndvi["land_cover_counts"]
    assert isinstance(counts, dict)
    assert counts["cloud_masked"] == 1
    svg_ndvi = tmp_path / "ndvi.svg"
    export_ndvi_svg(ndvi, svg_ndvi)
    assert "<svg" in svg_ndvi.read_text(encoding="utf-8")
