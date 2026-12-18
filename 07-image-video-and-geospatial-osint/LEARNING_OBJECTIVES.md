# Module 07 — Learning Objectives

Upon completing Module 07, you will be able to:

1. **Dissect Image & Video Internals**: Explain pixel color spaces, lossless vs JPEG 8x8 DCT lossy quantization, recompression artifacts, EXIF/IPTC/XMP metadata tags, `MP4`/`MKV`/`WebM` container boxes, `I`/`P`/`B` GoP frames, and `PTS`/`DTS` timing (`07-02`, `07-03`, `07-07`).
2. **Compute & Calibrate Similarity Hashes**: Contrast cryptographic `SHA-256` against perceptual `aHash`, `dHash`, and DCT `pHash`; calculate Hamming distances manually; and tune threshold false-positive/false-negative curves across cropped, scaled, and recompressed images (`07-04`, `LAB-07-02`).
3. **Conduct Sound Media Provenance & OCR/Audio Audits**: Trace reverse image earliest-appearance dates, evaluate why ELA/metadata checks fail to prove forgery alone, audit **C2PA** manifests honestly, run **Tesseract/FFmpeg**, and quantify `CER`/`WER` transcript accuracy (`07-05`, `07-06`, `07-09`, `07-10`, `07-11`, `LAB-07-03`–`05`).
4. **Master Coordinate Systems & Spatial Geodesy**: Convert DD vs DMS, differentiate `WGS84` (`EPSG:4326`), `Web Mercator` (`EPSG:3857`), and `UTM` zones, compute **Haversine** surface distances, and validate `GeoJSON`/`GeoPackage` features (`07-12`–`07-14`, `LAB-07-06`).
5. **Analyze Multispectral Satellite Telemetry & Chronolocation**: Explain optical, SAR, spectral bands, false-color composites, **NDVI** formulas, and historical satellite change detection cleanly; triangulate landmark geometry and shadow-angle constraints (`07-15`–`07-18`, `LAB-07-07`, `LAB-07-08`).
