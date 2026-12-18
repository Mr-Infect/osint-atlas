# SOP: Historical Imagery & Environmental Change Comparison

1. **Define Change Question & Scale (`GSD`)**: Ensure object size exceeds `~2–3x` sensor pixel resolution (`>= 20–30m` structures for `10m` Sentinel-2).
2. **Match Phenological Seasons**: Compare anniversary dates (`July 2024` vs `July 2026`, not summer vs winter) so normal harvest or foliage cycles do not mimic deforestation.
3. **Screen Clouds & Shadows First**: Inspect optical cloud masks; switch to **Sentinel-1 SAR** under persistent cloud cover.
4. **Compute & Validate Indices (`osint-raster`)**: Calculate `NDVI` deltas alongside true-color RGB visual confirmation before attributing construction, flood extent, or drought.
