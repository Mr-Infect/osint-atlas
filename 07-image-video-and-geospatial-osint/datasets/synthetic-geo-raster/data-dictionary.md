# Synthetic Geo & Raster Baseline Data Dictionary

- **License**: CC BY-SA 4.0 (`LICENSE-CONTENT`), synthetic coordinates & reflectance grids (`osint-atlas`).
- **`civic_landmarks.geojson`**: RFC 7946 `FeatureCollection` using `[longitude, latitude]` WGS84 coordinates around Seattle public landmarks and a synthetic monitoring polygon (`Cedar Basin Monitoring Zone`).
- **`sentinel_t1_20250715.json` / `sentinel_t2_20260715.json`**: Anniversary-month `6x6` normalized reflectance arrays (`red`, `nir`, `cloud_mask` where `1 = cloud occluded`), modeling a localized forest-to-bare-pad clearing (`NDVI +0.76 -> +0.04`) adjacent to a stable reservoir (`NDVI < 0`).
