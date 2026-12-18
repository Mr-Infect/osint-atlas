# Tool Guide: Shapely

- **Official Documentation:** https://shapely.readthedocs.io/
- **License:** BSD 3-Clause License (wraps C++ GEOS `LGPL-2.1`) | **Last Verified:** `2026-12-17`
- **Associated Labs:** `LAB-07-06` (`optional`; pure-Python point-in-polygon & validation built cleanly into `osint-geojson`)

## 1. Purpose & Geometric Operations
Planar computational geometry engine (`Point`, `LineString`, `Polygon`, `.contains()`, `.intersects()`, `.is_valid`, `make_valid()`).
- **Important Distinction**: Shapely operates strictly in **flat 2D Cartesian space**—it knows zero Earth curvature or EPSG CRS rules! Supply already-projected metric coordinates (`UTM`) or understand its bounds cleanly before using `.area` / `.distance()`.
