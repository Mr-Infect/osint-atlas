# LAB-02-05 Objectives

1. Extract PNG `tEXt` chunk keys, JPEG EXIF/XMP flags, and PDF `/Info` fields passively using `osint-meta`.
2. Detect static `/OpenAction` and `/URI` canary indicators inside a raw PDF without rendering it.
3. Strip outgoing PNG and JPEG metadata into clean copies via `osint-redact` while preserving raw evidence hashes.
