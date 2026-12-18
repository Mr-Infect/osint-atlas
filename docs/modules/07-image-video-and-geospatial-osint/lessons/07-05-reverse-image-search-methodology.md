# Lesson 07-05: Reverse Image Search Methodology

**Lesson ID:** `07-05` | **Estimated Duration:** 70 minutes | **Prerequisites:** `07-01`, `07-04`, Module 03 (`03-07`, `03-12`)

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Design a structured **multi-crop, multi-engine reverse image search** strategy using distinct background/landmark crops rather than just raw full-frame uploads.
2. Distinguish **earliest known indexed publication** from true **original capture date** (handling upload delays and deleted pre-index posts).
3. Separate **primary authentic upload** vs **cropped/watermarked derivative** via resolution, compression quality, aspect margin, and web-archive timestamps.
4. Preserve investigator OPSEC (`Module 02`) so uploading a sensitive investigation image to public search engines does not leak confidential internal leaks!

---

## 1. Strategic Query Formulation (Cropping & Mirroring)
Simply uploading an entire screenshot often fails because overlaid captions, border frames, or foreground subjects dominate engine embeddings:
1. **Strip UI Chrome First**: Crop tightly around the raw scene excluding platform borders/memes.
2. **Isolate High-Entropy Architectural/Natural Sub-Crops**: Upload distinct crops targeting (a) unique signage/murals, (b) building facade windows/roofline, or (c) distant bridge/mountain silhouettes!
3. **Test Horizontal Mirror (`Flip`)**: Reposters regularly mirror videos/photos horizontally to evade automated copyright filters—test flipped crops if exact matches miss.
4. **Compare Multiple Engines**: Different visual search indexes crawl different geographic web ecosystems (`Google Lens` general web/products, `Bing Visual Search`, `TinEye` exact/historical domain index, `Yandex Images` notable for Eastern European/architecture similarity—while upholding strict OPSEC awareness regarding external query retention!).

---

## 2. OPSEC Warning Before Uploading Any Image!
**Never upload unredacted confidential client photos, sensitive internal screenshots, or non-public evidence to public web reverse-image engines.** External upload endpoints retain query bytes and associate your network IP/browser profile with interest in that exact asset (`02-03`). Prefer cropped non-sensitive landmarks or offline local perceptual matching (`osint-img-dup`) first.

---

## 3. Determining Original vs. Derivative Version
When reverse search returns 12 copies across dates `2021`–`2026`:
- **Higher Pixel Dimensions & Uncropped Margins**: Derivatives are usually cropped/recompressed smaller; the version revealing extra sidewalk/sky along margins is typically upstream!
- **Earliest Indexed Date != Capture Date**: A photo taken offline in `2018` may only hit public web indexes in `2022` (`Earliest Known Publication` is an **upper bound on capture time**: captured *on or before* $t_{\text{pub}}$!).
- **Cross-Check Web Archives (`Wayback Machine` / `ArchiveBox`)**: Verify whether claimed 2021 publication dates reflect genuine historical DOM captures rather than backdated blog CMS timestamps (`03-07`).

---

## 4. Knowledge Check
1. **Reverse image search returns an uncropped copy `2400x1600` published in 2021 and a cropped viral copy `900x900` posted yesterday. What does this tell you?**
   - *Answer*: The viral post is a cropped derivative of media published at least as early as `2021` (strong evidence against "breaking event from yesterday").
2. **Why is "Earliest Known Publication Date" an upper bound rather than an exact capture date?**
   - *Answer*: Media may sit offline on private drives for months or years before its first public web upload, so capture occurred *on or before* the earliest archived appearance.

---

## 5. Key Takeaways & References
- Query cropped landmarks cleanly; test horizontal flips when exact searches fail.
- Never upload confidential internal imagery to public engines; establish earliest publication via archived timestamps + wider uncropped dimensions.

**References:**
- `M07-REF-16`: Bellingcat Reverse Image Verification Workflows (https://www.bellingcat.com/resources/)

**Next Recommended Lesson:** [07-06: Image Manipulation and Forensic Limitations](07-06-image-manipulation-and-forensic-limitations.md)
