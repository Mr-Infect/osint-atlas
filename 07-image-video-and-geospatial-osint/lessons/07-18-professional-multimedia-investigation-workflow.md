# Lesson 07-18: Professional Multimedia Investigation Workflow

**Lesson ID:** `07-18` | **Estimated Duration:** 70 minutes | **Prerequisites:** `07-01`–`07-17`

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Execute a unified, audit-grade **end-to-end IMINT/Video/Audio/GEOINT workflow** from binary preservation to final geolocation/chronolocation reporting.
2. Select minimum-footprint tooling (`osint-img-meta`, `osint-phash`, `FFmpeg`/`FFprobe`, `Tesseract`, `osint-coord`, `osint-geojson`, `osint-raster`, `QGIS`) matching hardware limits (`4–8 GB RAM`).
3. Present confidence ratings cleanly alongside contradictory anomalies, platform recompression noise, and alternative benign hypotheses.

---

## 1. End-to-End Verification Pipeline

```
  [1. Evidence Preservation] ---> Acquire unmodified bytes -> Compute SHA-256 manifest (`osint-manifest`).
              |
  [2. Container & Provenance] --> Inspect binary format, EXIF/IPTC/XMP (`osint-img-meta`), FFprobe streams, C2PA.
              |
  [3. Discovery & Hashing] -----> Compute `aHash/dHash/pHash` (`osint-phash`) + cropped reverse search (`earliest pub`).
              |
  [4. Text, Audio & Scenes] ----> Extract keyframes (`osint-video`), verify audio spectrograms, OCR/WER audit (`osint-ocr`).
              |
  [5. Geo & Chronolocation] ----> Convert `WGS84 <-> UTM`, verify OSM sightlines, compute shadows + `NDVI` change (`osint-raster`).
              |
  [6. Synthesis & ACH] ---------> Weigh competing hypotheses (`Authentic / Re-used / Edited`), report bounded confidence.
```

---

## 2. Final Quality Gate Checklist
Before publishing any visual or geospatial conclusion:
- [ ] Unmodified files preserved cleanly alongside verified `SHA-256` manifest.
- [ ] Binary magic bytes match file extensions (`07-02`).
- [ ] Missing EXIF or absent C2PA was **not** treated as proof of forgery.
- [ ] Any ELA/heatmap clue was subordinated to physical optics + earliest-publication context (`07-06`).
- [ ] GeoJSON axis order (`[lon, lat]`), CRS datum (`WGS84` vs `UTM`), and decimal precision bounds verified (`07-12`–`07-14`).
- [ ] Non-target private individuals and sensitive live military/residential targets strictly excluded (`ETHICS.md`).

---

## 3. Knowledge Check
1. **Which single combination of findings suffices to refute a fake "breaking flood today" photo cleanly with High Confidence?**
   - *Answer*: Earliest-known web archive appearance years earlier (`t_pub`), contradicted physical weather/cloud/NDVI state in current Sentinel-1/2 imagery, and preserved SHA-256 provenance of original evidence.

---

## 4. Key Takeaways & References
- Integrate container telemetry, perceptual similarity, earliest web archive date, physical geography, and solar geometry—never trust a single automated detector in isolation.

**References:**
- `M07-REF-16`: Bellingcat Open Source Verification Toolkit
- `M07-REF-17`: Berkeley Protocol Ch. 5–7

**Next Recommended Step:** [Module 07 Methodologies](../methodologies/image-provenance-verification.md), [Tool Guides](../tools/ffmpeg.md), and [LAB-07-01](../labs/lab-07-01-image-metadata-investigation/README.md)
