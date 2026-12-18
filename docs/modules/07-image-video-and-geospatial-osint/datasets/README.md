# Module 07 Synthetic Multimedia & Geospatial Datasets

All datasets in Module 07 are 100% synthetic or derived strictly from public civic landmarks and deterministic generators — zero private residences, zero real-person biometrics, zero restricted military imagery.

## Committed Small Geospatial & Raster Baseline (`synthetic-geo-raster/`)
- `civic_landmarks.geojson`: RFC 7946 `FeatureCollection` covering public civic landmarks & watershed polygon (`Northwind Municipal Plaza`, `Oakridge Civic Bridge`, `Harbor Observation Pier`).
- `sentinel_t1_20250715.json` & `sentinel_t2_20260715.json`: Deterministic anniversary-date `6x6` Red/NIR synthetic reflectance rasters (`B4`/`B8`) with explicit `cloud_mask` cells demonstrating `NDVI` clearing & water-extent changes.
- `schema.json`, `data-dictionary.md`, and `manifest.json` (`SHA-256` verified).

## Media Generators Inside Labs
Rather than committing large multi-megabyte binary videos or images to Git, `LAB-07-01` through `LAB-07-05` generate crisp `.png`, `.jpg`, and multi-scene `.mp4` / `.wav` assets deterministically on local disk inside `lab-work/` using Python stdlib, `ImageMagick`, and `FFmpeg`.
