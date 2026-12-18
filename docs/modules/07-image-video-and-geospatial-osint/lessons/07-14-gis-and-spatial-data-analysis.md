# Lesson 07-14: GIS and Spatial Data Analysis

**Lesson ID:** `07-14` | **Estimated Duration:** 75 minutes | **Prerequisites:** `07-13`

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Contrast **vector** geometries (`Point`, `LineString`, `Polygon`, `MultiPolygon`) with **raster** continuous grid layers.
2. Validate and parse **GeoJSON (`RFC 7946`)** cleanly, enforcing strict **`[longitude, latitude]`** order and closed polygon linear rings.
3. Compare **GeoJSON**, **KML**, **GeoPackage (`.gpkg`)**, and legacy **Shapefile (`.shp`)** formats for evidence exchange.
4. Execute **bounding-box filtering**, **point-in-polygon tests**, and **spatial joins** cleanly via `Shapely`/`GeoPandas` or `osint-geojson`.

---

## 1. Vector vs. Raster Formats Compared

| Format | Type | Specification & Pitfalls | Recommended OSINT Role |
|---|---|---|---|
| **GeoJSON (`RFC 7946`)** | Vector (JSON) | Strict **WGS84** `[lon, lat]`; `FeatureCollection`; human-readable | Primary lightweight exchange & web maps (`Folium`) |
| **GeoPackage (`.gpkg`)** | Vector + Raster (`SQLite`) | Single self-contained file, arbitrary CRS, supports spatial R-tree index (`> 2GB`) | Preferred QGIS desktop project database |
| **KML / KMZ** | Vector (XML) | `Google Earth` standard (`lon,lat[,alt]`), zipped `.kmz` supports overlays | Interactive landmark/terrain tour sharing |
| **Shapefile (`.shp`)** | Vector (Legacy binary) | Requires **3–6 sidecar files** (`.shp`, `.shx`, `.dbf`, `.prj`), `10`-char column name cutoff, `2 GB` limit | Legacy government portals only; convert to `.gpkg`/GeoJSON! |

---

## 2. RFC 7946 GeoJSON Validation Traps
Every analyst eventually trips on these three RFC 7946 rules:
1. **Axis Reversal (`[lon, lat]`)**: Putting `[47.6062, -122.3321]` inside GeoJSON places Washington state landmarks onto Antarctica (`-122°` latitude is even out of range `[-90, 90]`!)!
2. **Closed Polygon Rings**: The first and last coordinate pairs of every Polygon ring *must match identically* (`ring[0] == ring[-1]`), with at least `4` vertices (`[A, B, C, A]`).
3. **Self-Intersections ("Bowtie Polygons")**: Crossing perimeter segments create invalid topologies that break area calculations and spatial joins until repaired (`buffer(0)` in Shapely).

---

## 3. Bounding Boxes & Spatial Joins (`Local processing`)
Instead of scanning millions of complex polygon vertices during a regional check (`Is asset X inside watershed polygon W?`), GIS engines execute a **two-phase filter**:
1. **Fast Bounding Box (`BBox = [min_lon, min_lat, max_lon, max_lat]`)**: Eliminates 99% of distant polygons in $O(1)$ float comparisons.
2. **Exact Ray-Casting / Winding Point-in-Polygon**: Tests remaining candidates cleanly.

```bash
# Command Type: Local processing (verified via osint-geojson CLI in LAB-07-06)
.venv/bin/python -c '
# Quick GeoJSON structural check: [lon, lat] range sanity
lon, lat = -122.3321, 47.6062
assert -180.0 <= lon <= 180.0 and -90.0 <= lat <= 90.0
print("Valid WGS84 RFC 7946 order:", [lon, lat])
'
```

---

## 4. Knowledge Check
1. **A researcher transfers an official `parcels.shp` file by emailing only `parcels.shp` without `parcels.dbf` or `parcels.prj`. What fails?**
   - *Answer*: Attribute columns live in `.dbf`, index offsets in `.shx`, and the Coordinate Reference System in `.prj`—a lone `.shp` lacks geometry-attribute rows and CRS metadata! Use single-file `.gpkg` or `.geojson` instead.
2. **How can you spot an inverted `[lat, lon]` GeoJSON error before even opening QGIS?**
   - *Answer*: Any latitude magnitude `> 90°` (`abs(coord[1]) > 90`) immediately fails schema bounds, and valid US/Europe points suddenly plot in Antarctica or the Indian Ocean!

---

## 5. Key Takeaways & References
- Standardize interchange on **RFC 7946 GeoJSON** (`[lon, lat]`) and **GeoPackage** (`.gpkg`).
- Validate ring closure and axis bounds automatically before spatial joins.

**References:**
- `M07-REF-09`: RFC 7946 GeoJSON Format (https://datatracker.ietf.org/doc/html/rfc7946)
- `M07-REF-12`: GeoPandas & Shapely Docs (https://geopandas.org/)

**Next Recommended Lesson:** [07-15: Satellite Imagery and Remote Sensing](07-15-satellite-imagery-and-remote-sensing.md)
