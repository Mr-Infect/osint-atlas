# SOP: Image Provenance Verification

1. **Preserve Raw File & Hash (`osint-manifest`)**: Save untouched binary download + collection UTC timestamp before opening in any editor.
2. **Verify Binary Type (`osint-img-meta`)**: Check magic bytes (`PNG`, `JPEG`, `WebP`) and inspect EXIF/IPTC/XMP/C2PA manifests.
3. **Strip UI Chrome & Compute Perceptual Hashes (`osint-phash`)**: Compute `aHash`/`dHash`/`pHash` for local deduplication (`osint-img-dup`).
4. **Reverse Search Sub-Crops Safely**: Query cropped non-confidential background landmarks across multiple engines to establish **earliest known publication date** (`upper bound`).
5. **Physical Scene & Archive Validation**: Check shadow azimuth/elevation, reflections, perspective, and cross-check claimed event context against historical imagery before assigning confidence.

```mermaid
flowchart TD
    A[Raw Image Captured + SHA-256] --> B{C2PA Valid Trusted CA?}
    B -->|Yes| C[Inspect Signed Assertions & Hash Match]
    B -->|No / Stripped| D[Inspect EXIF/XMP/Thumbnail + Physical Scene]
    D --> E[Cropped Reverse Image Search]
    E --> F{Found Earlier Archive?}
    F -->|Yes| G[Flag Re-used / Miscaptioned Derivative]
    F -->|No| H[Geolocate & Chronolocate Landmarks + Shadows]
    C --> I[Assign Calibrated Confidence + Gaps]
    G --> I
    H --> I
```
