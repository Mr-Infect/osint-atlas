# Objectives — LAB-07-08

1. Match `viral_plaza_crop.png` against `archive_plaza_2021.png` via perceptual hashing despite re-encoding/resizing (`SHA-256` differs!).
2. Validate geographic coordinate location (`Seattle` `47.6062°, -122.3401°` vs false Miami claim) and verify Haversine separation (`> 4,300 km`).
3. Compute solar shadow elevation angle (`36.87°`) and verify earliest archival lower/upper bounds (`not after 2021-08-19`) cleanly.
4. Report final calibrated provenance verdict + `SHA-256` manifest.
