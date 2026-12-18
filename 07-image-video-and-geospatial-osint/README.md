# Module 07 — Image, Video, and Geospatial OSINT

**Module ID:** `M07` | **License:** CC BY-SA 4.0 (`LICENSE-CONTENT`) | **Estimated Study Time:** 28–35 hours

Multimedia and Geospatial Intelligence (IMINT/GEOINT/SOCMINT verification) bridge pixel bytes, container codecs, cryptographic content provenance, optical/multispectral satellite telemetry, and physical geography. In real-world OSINT investigations, images and video clips routinely suffer **compression re-encoding, EXIF stripping, deliberate mis-captioning, or generative tampering**. Treating an unverified screenshot, a missing metadata block, or a raw commercial Error Level Analysis heatmap as "proof" produces critical false findings.

Module 07 develops deep technical fluency from byte-level formats (`JPEG` 8x8 DCT quantization, `PNG` chunks, `RIFF/WebP`, `ISOBMFF/MP4` `moov`/`mdat` boxes, `I/P/B` GoP frames) through perceptual hashing mathematics (`aHash`, `dHash`, `pHash` via DCT, Hamming distance calibration), OCR and speech transcription error quantification (`CER`/`WER`), cryptographic provenance (`C2PA` vs missing credentials), coordinate reference transformations (`WGS84`/`EPSG:4326` -> `Web Mercator EPSG:3857` -> `UTM`), Haversine geodesy, **NDVI** remote sensing, and shadow/chronolocation verification—all without requiring paid subscriptions, GPUs, or invasive surveillance.

> **Ethical & Legal Boundary:** All imagery, video, audio, GIS geometries, and rasters use controlled synthetic generation (`FFmpeg`, `ImageMagick`, pure-Python PNG/BMP/WAV), public civilian landmarks, or open environmental/humanitarian examples (`ETHICS.md`). OSINT-ATLAS strictly prohibits exercises locating private residences, identifying unknown private individuals via biometric scraping, or supporting live operational military targeting.

## Module Structure

| Component | Target Files | Quick Links |
|---|---|---|
| Core Guides | Objectives, prerequisites, study guide, GOSI alignment, glossary, review | [LEARNING_OBJECTIVES.md](LEARNING_OBJECTIVES.md), [STUDY_GUIDE.md](STUDY_GUIDE.md), [EXAM_ALIGNMENT.md](EXAM_ALIGNMENT.md), [GLOSSARY.md](GLOSSARY.md), [MODULE_REVIEW.md](MODULE_REVIEW.md) |
| Lessons (18) | Image internals (`07-01`–`07-06`), Video/Audio/Provenance (`07-07`–`07-11`), GEOINT/RS/Chronolocation (`07-12`–`07-18`) | [07-01: Fundamentals](lessons/07-01-multimedia-intelligence-fundamentals.md) |
| Tool Guides (23) | ExifTool, ImageMagick, Pillow, OpenCV, ImageHash, FFmpeg, FFprobe, Tesseract, OCRmyPDF, Audacity, Whisper, C2PA, QGIS, GDAL, GeoPandas, Shapely, PyProj, Rasterio, Folium, OSM, Google Earth, Copernicus, USGS | [tools/](tools/ffmpeg.md) |
| SOPs & Cheat Sheet | 6 reusable SOP decision trees + formula sheet | [SOPs](methodologies/image-provenance-verification.md), [Cheat Sheet](cheat-sheets/multimedia-geoint-cheatsheet.md) |
| Laboratories (8) | Metadata, perceptual hashing, manipulation checks, video frames, OCR/WER, GIS CRS, NDVI raster, landmark provenance | [LAB-07-01](labs/lab-07-01-image-metadata-investigation/README.md) .. [LAB-07-08](labs/lab-07-08-multimedia-verification-investigation/README.md) |
| Case Studies (3) | Image reuse context, video timeline reconstruction, historical satellite environmental change | [cs-07-01](case-studies/cs-07-01-image-reuse-and-misleading-context.md) |
| Assessment | 60 original M07 questions (`EXIF`, hashing, codecs, `CER/WER`, `WGS84/UTM`, `NDVI`, solar chronolocation) | [module-07-questions.json](assessments/module-07-questions.json) |
