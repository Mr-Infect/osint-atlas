# Tool Guide: PyProj (`PROJ`)

- **Official Repository / Docs:** https://github.com/pyproj4/pyproj
- **License:** MIT License | **Last Verified:** `2026-12-17`
- **Associated Labs:** `LAB-07-06` (lightweight pure-Python UTM/DMS/Haversine alternative: `osint-coord`)

## 1. Purpose & Critical `always_xy=True` Parameter
Python wrapper for PROJ handling datum shifts, `EPSG:4326` <-> UTM transformations, and exact Karney ellipsoidal geodesics (`Geod(ellps="WGS84").inv()`).

```python
# PyProj best practice: ALWAYS pass always_xy=True so axis order is (lon, lat)!
# from pyproj import Transformer
# t = Transformer.from_crs("EPSG:4326", "EPSG:32610", always_xy=True)
# easting, northing = t.transform(-122.3321, 47.6062)
```
- **Axis Order Bug (`EPSG:4326` Trap)**: Without `always_xy=True`, PROJ >= 6 honors strict EPSG `(lat, lon)` ordering, silently swapping X/Y when passed `[lon, lat]` GeoJSON coordinates!
