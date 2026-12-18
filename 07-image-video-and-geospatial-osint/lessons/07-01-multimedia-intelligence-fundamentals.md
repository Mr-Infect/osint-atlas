# Lesson 07-01: Multimedia Intelligence Fundamentals

**Lesson ID:** `07-01` | **Estimated Duration:** 75 minutes | **Prerequisites:** Module 01, Module 02 (`02-09`), Module 06 (`06-11`, `06-12`)

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Define the **multimedia evidence pipeline** across Images, Video, Audio, Documents, and Geospatial context (**IMINT/GEOINT/OSINT**).
2. Separate **file-byte integrity** (`SHA-256` custody) from **semantic authenticity** ("does this scene actually depict Event X at Time T and Place P?").
3. Explain why automated forensic tools ("deepfake score", "ELA heatmap", "missing EXIF") fail when separated from external corroboration.
4. Establish ethical boundaries prohibiting private-person biometric identification, residential targeting, and unauthorized collection.

---

## 1. Beyond Visual Intuition: Why Eyes Deceive Analysts
Photographs and videos carry high psychological persuasion ("seeing is believing"). Yet in modern open-source investigations, visual persuasion creates predictable traps:
1. **Miscaptioned Authentic Media ("Cheapfakes")**: Genuine footage from a different year or city requires zero Photoshop skills to spread false claims.
2. **Recompression Noise**: Social platforms decode, downscale, strip metadata, and re-encode every uploaded photo—erasing original camera EXIF and injecting new compression artifacts cleanly into authentic snapshots.
3. **Hostile Metadata & Perspective Spoofing**: EXIF timestamps reflect camera clock settings (or trivial `ExifTool` writes), while wide-angle lenses distort relative scale and sightlines.

---

## 2. Four Verification Dimensions in Every Multimedia Case

```
  [1. File & Cryptographic Custody] -> Preserve exact downloaded bytes + SHA-256 + URL/UTC log.
                 |
  [2. Technical Container Inspection] -> Binary header, EXIF/IPTC/XMP, C2PA, codec streams, quantization.
                 |
  [3. Comparative Similarity & Origin] -> SHA-256 deduplication, aHash/dHash/pHash, reverse image search.
                 |
  [4. Physical World Corroboration] -> Landmarks, OSM/GIS, satellite revisit dates, solar shadow geometry.
```

---

## 3. Ethical Guardrails in Visual & Geospatial OSINT
- **No Unbounded Facial Recognition Against Private Citizens**: Biometric matching carries demographic error skew and severe privacy harm (`07-06`). OSINT-ATLAS restricts identity attribution to consented/synthetic/publicly verified institutional artifacts.
- **No Private Residence or Sensitive Live-Target Support**: Geolocation exercises use public landmarks, historic scenes, environmental indicators, and civilian infrastructure (`ETHICS.md`).

---

## 4. Knowledge Check
1. **Why can two identical photographs on disk produce completely different `SHA-256` hashes?**
   - *Answer*: Any single metadata tag modification, social-platform JPEG re-encoding, or pixel crop produces a wholly new SHA-256 digest via the cryptographic avalanche effect.
2. **Which stage of the multimedia pipeline resolves whether a 2026 viral photo was actually captured in 2019?**
   - *Answer*: Stage 3 (reverse-image earliest-publication tracing) paired with Stage 4 (historical imagery/infrastructure verification), never EXIF alone.

---

## 5. Key Takeaways & References
- Separate **chain-of-custody bytes** (`SHA-256`) from **physical scene truthfulness**.
- Pair container telemetry with chronological and geospatial corroboration.

**References:**
- `M07-REF-17`: Berkeley Protocol Ch. 5–6

**Next Recommended Lesson:** [07-02: Digital Image Architecture and Formats](07-02-digital-image-architecture-and-formats.md)
