# SOP: Image Metadata Analysis

1. **Run Non-Mutating Extraction**: Use `exiftool` or `osint-img-meta` cleanly in read-only mode.
2. **Separate Containers**: Audit **EXIF** (`IFD0`, `ExifIFD`, `GPSInfo`), **IPTC** editorial headers, **XMP** edit history, and **`IFD1` embedded thumbnails**.
3. **Check Chronological Coherence**: Compare `DateTimeOriginal`, `ModifyDate`, `OffsetTimeOriginal`, and UTC `GPSDateStamp`. Notice silent camera-clock drift (`2000-01-01`) vs deliberate software backdating!
4. **Evaluate Strip Hypotheses**: Absence of metadata on web/social images reflects normal CDN sanitization rather than proof of manipulation. Never fabricate conclusions from missing EXIF.
