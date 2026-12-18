# Case Study 07-01: Image Reuse and Misleading Publication Context

**Case ID:** `CS-07-01` | **Status:** Synthetic Educational Scenario | **Related Labs:** `07-04`, `07-05`, `07-17`, `LAB-07-08`

---

## 1. Background & Intelligence Requirements
A viral December 2026 post circulating `viral_plaza_crop.png` claimed an ongoing structural evacuation in **Miami, FL** based on crisp harbor plaza damage.
- **PIR-01**: Verify whether `viral_plaza_crop.png` documents a new December 2026 emergency in Miami or reused historical imagery.

## 2. Investigation Scope, Evidence & Methodology
- Preserved unmodified download + `SHA-256` manifest (`manifest.json`), audited EXIF/XMP metadata (`stripped`), computed perceptual `dHash`/`pHash` matching against public plaza archives (`07-04`), ran Haversine separation checks (`osint-coord`), and calculated solar shadow elevation (`atan(1.80 / 2.40)`).

## 3. Technical Reasoning & Alternative Explanations
- **Metadata Absence**: `viral_plaza_crop.png` carried zero EXIF tags—unremarkable due to social CDN stripping (`07-03`).
- **Perceptual Similarity**: `SHA-256` differed due to `75%` downscaling, yet 2D-DCT `pHash` matched archived `archive_plaza_2021.png` (`earliest_indexed_utc = 2021-08-19T18:10:00Z`) within `<= 6` bits.
- **Geolocation & Solar Physics**: Landmarks align cleanly with **Seattle Waterfront Pier (`47.6062°, -122.3401°`)**, `> 4,390 km` northwest of Miami. Furthermore, a measured shadow angle of **`36.87°`** is physically impossible at solar noon in Seattle in mid-December (`~19°` max)!
- **Alternative Hypothesis Considered**: Could an identical concrete plaza bollard exist at a different coastal pier? Sightline geometry + perceptual structure match + historical archive timestamp jointly reject that alternative.

## 4. Findings, Confidence & Lessons Learned
- **Verdict (`High Confidence`)**: Reused/miscaptioned `2021` Seattle archival media falsely attributed to December `2026` in Miami.
- **Lesson**: When platform stripping removes EXIF cleanly, perceptual hashing + landmark triangulation + solar elevation still settle provenance decisively without touching private sensors.

**References:**
- `M07-REF-03`: ImageHash Documentation
- `M07-REF-16`: Bellingcat Geolocation & Chronolocation Methodology
