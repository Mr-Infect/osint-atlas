# SOP: Geospatial Evidence Verification

1. **Enforce Ethical Target Scope**: Verify public landmarks, infrastructure, or environmental basins only—never private residences or live military targeting.
2. **Standardize Coordinate Notation (`osint-coord`)**: Verify `N/S` and `E/W` signs cleanly; verify `GeoJSON` `[longitude, latitude]` order (`osint-geojson`).
3. **Match CRS to Task**: Use `WGS84 (EPSG:4326)` + **Haversine / geodesic** formulas for long baselines; reproject into local **UTM zone** for meter-scale building polygons and buffers.
4. **Corroborate Line of Sight**: Confirm angular azimuth alignment across >= 3 fixed permanent features (rooftops, road markings, bridge trusses) against `OpenStreetMap` + overhead satellite views, reporting explicit uncertainty bounds (`± m`).
