"""RFC 7946 GeoJSON validator, point-in-polygon tester, bounding-box & SVG exporter.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path

from osint_atlas.logging_utils import configure_logging


def point_in_polygon(lon: float, lat: float, ring: list[list[float]]) -> bool:
    """Ray-casting point-in-polygon check over `[lon, lat]` closed ring."""
    inside = False
    n = len(ring)
    if n < 4:
        return False
    j = n - 1
    for i in range(n):
        xi, yi = ring[i][0], ring[i][1]
        xj, yj = ring[j][0], ring[j][1]
        intersect = ((yi > lat) != (yj > lat)) and (
            lon < (xj - xi) * (lat - yi) / ((yj - yi) or 1e-12) + xi
        )
        if intersect:
            inside = not inside
        j = i
    return inside


def validate_geojson_file(path: Path) -> dict[str, object]:
    """Validate RFC 7946 FeatureCollection structure, `[lon, lat]` bounds, and ring closure."""
    if not path.is_file():
        raise FileNotFoundError(f"GeoJSON file not found: {path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("type") != "FeatureCollection":
        raise ValueError("GeoJSON root must be an object with type='FeatureCollection'.")
    features = data.get("features")
    if not isinstance(features, list):
        raise ValueError("FeatureCollection missing 'features' array.")

    errors: list[str] = []
    all_pts: list[tuple[float, float]] = []
    polygons: list[list[list[float]]] = []
    points: list[tuple[str, float, float]] = []

    def check_coord(c: object, label: str) -> tuple[float, float] | None:
        if not isinstance(c, list) or len(c) < 2:
            errors.append(f"{label}: invalid coordinate tuple")
            return None
        lon, lat = float(c[0]), float(c[1])
        if not (-180.0 <= lon <= 180.0) or not (-90.0 <= lat <= 90.0):
            errors.append(f"{label}: out-of-range [lon={lon}, lat={lat}] (check swapped lat/lon!)")
            return None
        all_pts.append((lon, lat))
        return (lon, lat)

    for idx, feat in enumerate(features):
        geom = feat.get("geometry") or {}
        gtype = geom.get("type")
        coords = geom.get("coordinates")
        props = feat.get("properties") or {}
        fid = str(props.get("name") or props.get("id") or f"feat-{idx}")
        if gtype == "Point":
            pt = check_coord(coords, fid)
            if pt:
                points.append((fid, pt[0], pt[1]))
        elif gtype == "LineString" and isinstance(coords, list):
            for c in coords:
                check_coord(c, fid)
        elif gtype == "Polygon" and isinstance(coords, list) and coords:
            ext_ring = coords[0]
            if not isinstance(ext_ring, list) or len(ext_ring) < 4:
                errors.append(f"{fid}: Polygon exterior ring must have >= 4 coordinates.")
                continue
            if ext_ring[0][:2] != ext_ring[-1][:2]:
                errors.append(f"{fid}: Polygon ring not closed (first != last coordinate).")
            valid_ring: list[list[float]] = []
            for c in ext_ring:
                pt = check_coord(c, fid)
                if pt:
                    valid_ring.append([pt[0], pt[1]])
            polygons.append(valid_ring)
        else:
            errors.append(f"{fid}: unsupported or invalid geometry type '{gtype}'.")

    bbox = None
    if all_pts:
        lons = [p[0] for p in all_pts]
        lats = [p[1] for p in all_pts]
        bbox = [round(min(lons), 6), round(min(lats), 6), round(max(lons), 6), round(max(lats), 6)]

    # Spatial containment check: which named Points fall inside Polygon 0
    inside_first_poly: list[str] = []
    if polygons and points:
        for fid, lon, lat in points:
            if point_in_polygon(lon, lat, polygons[0]):
                inside_first_poly.append(fid)

    return {
        "valid": len(errors) == 0,
        "feature_count": len(features),
        "point_count": len(points),
        "polygon_count": len(polygons),
        "bbox": bbox,
        "points_inside_first_polygon": inside_first_poly,
        "errors": errors,
    }


def export_geojson_svg(path: Path, svg_out: Path) -> None:
    """Render an offline equirectangular SVG map of valid GeoJSON Points and Polygons."""
    data = json.loads(path.read_text(encoding="utf-8"))
    summary = validate_geojson_file(path)
    bbox = summary.get("bbox")
    if not isinstance(bbox, list):
        raise ValueError("Cannot render SVG without valid geometry coordinates.")
    min_lon, min_lat, max_lon, max_lat = [float(x) for x in bbox]
    span_x = max(1e-5, max_lon - min_lon)
    span_y = max(1e-5, max_lat - min_lat)
    w, h, pad = 640.0, 420.0, 40.0

    def proj(lon: float, lat: float) -> tuple[float, float]:
        x = pad + ((lon - min_lon) / span_x) * (w - 2 * pad)
        y = h - pad - ((lat - min_lat) / span_y) * (h - 2 * pad)
        return x, y

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {int(w)} {int(h)}">',
        f'<rect width="{int(w)}" height="{int(h)}" fill="#0f172a"/>',
        '<text x="320" y="24" fill="#f8fafc" font-size="13" font-family="DejaVu Sans, Arial" '
        'text-anchor="middle">Offline GeoJSON Feature Visualization</text>',
    ]
    for feat in data.get("features", []):
        geom = feat.get("geometry") or {}
        gtype = geom.get("type")
        coords = geom.get("coordinates")
        if gtype == "Polygon" and coords:
            pts_str = " ".join(
                f"{proj(c[0], c[1])[0]:.1f},{proj(c[0], c[1])[1]:.1f}" for c in coords[0]
            )
            lines.append(
                f'<polygon points="{pts_str}" fill="#1e3a8a" fill-opacity="0.45" '
                'stroke="#38bdf8" stroke-width="2"/>'
            )
        elif gtype == "LineString" and coords:
            pts_str = " ".join(
                f"{proj(c[0], c[1])[0]:.1f},{proj(c[0], c[1])[1]:.1f}" for c in coords
            )
            lines.append(
                f'<polyline points="{pts_str}" fill="none" stroke="#fbbf24" stroke-width="2"/>'
            )
        elif gtype == "Point" and coords:
            px, py = proj(coords[0], coords[1])
            lines.append(
                f'<circle cx="{px:.1f}" cy="{py:.1f}" r="5" fill="#34d399" stroke="#fff"/>'
            )
    lines.append("</svg>")
    svg_out.parent.mkdir(parents=True, exist_ok=True)
    svg_out.write_text("\n".join(lines), encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-geojson."""
    parser = argparse.ArgumentParser(
        prog="osint-geojson",
        description="Validate RFC 7946 GeoJSON geometries, containment, and export SVG.",
    )
    parser.add_argument("geojson_path", type=Path)
    parser.add_argument("--svg", type=Path, default=None)
    parser.add_argument(
        "--log-level", default="WARNING", choices=("DEBUG", "INFO", "WARNING", "ERROR")
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-geojson."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=False)
    try:
        res = validate_geojson_file(args.geojson_path)
        if args.svg is not None and res["valid"]:
            export_geojson_svg(args.geojson_path, args.svg)
        print(json.dumps(res, indent=2))
        return 0 if res["valid"] else 1
    except (FileNotFoundError, ValueError, OSError, json.JSONDecodeError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
