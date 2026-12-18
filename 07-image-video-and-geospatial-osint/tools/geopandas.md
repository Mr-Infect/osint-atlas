# Tool Guide: GeoPandas

- **Official Documentation:** https://geopandas.org/
- **License:** BSD 3-Clause License (NumFOCUS) | **Last Verified:** `2026-12-17`
- **Associated Labs:** `LAB-07-06` (`optional` heavy stack: pandas + shapely + pyproj + pyogrio; lightweight CLI: `osint-geojson` + `osint-coord`)

## 1. Purpose & Core Spatial Join Workflow
Extends Pandas DataFrames with a vectorized `geometry` column enabling clean `.read_file()`, `.to_crs("EPSG:32610")`, `.sjoin()` (spatial point-in-polygon joins), and `.to_file(..., driver="GeoJSON")`.

## 2. Crucial Pitfall
- Running `gdf.area` or `gdf.buffer(1000)` directly on `EPSG:4326` raises warnings or outputs square degrees / 1000 degrees (`earth-sized buffers!`). Always call `gdf.to_crs(epsg=32610)` first!
