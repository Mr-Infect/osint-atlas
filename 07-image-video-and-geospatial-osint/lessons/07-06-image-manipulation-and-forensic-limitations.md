# Lesson 07-06: Image Manipulation and Forensic Limitations

**Lesson ID:** `07-06` | **Estimated Duration:** 80 minutes | **Prerequisites:** `07-02`, `07-03`, `07-05`

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Inspect physical scene consistency (**lighting direction, shadow crispness, reflections, vanishing-point perspective**) systematically before relying on software filters.
2. Explain **Error Level Analysis (ELA)** mathematically and diagnose why naive JPEG ELA readings produce overwhelming false positives and false negatives on social media images.
3. Combine multi-evidence signals (`pixels + histograms + metadata + context`) honestly under uncertainty.
4. Explain technical accuracy, demographic bias, and privacy limits of **biometric facial recognition** in OSINT.

---

## 1. Scene Physics Checks (More Reliable Than Single Filters)
Human compositors routinely violate 3D optics even when pixels blend smoothly:
- **Shadow & Illumination Geometry**: In single-sunlight outdoor scenes, all shadows fall along consistent azimuth rays toward vanishing points relative to sun altitude; conflicting left-vs-right shadow casts expose pasted foreground objects!
- **Reflections & Transparency**: Water puddles, vehicle glass, and store windows reflect scene elements from inverted angles often forgotten during edits.
- **Clone-Stamp Pattern Repetition**: Duplicating uniform clouds/foliage leaves subtly repeating pixel textures detectable via visual zoom inspection.

---

## 2. Error Level Analysis (ELA): How It Works—and Why It Breaks
**ELA** re-saves a suspicious JPEG at a known reference quality (e.g., `Q=90` or `Q=95`) and computes the amplified pixel-wise residual error:
$$\text{ELA}(x, y) = \gamma \cdot \bigl| I(x, y) - \operatorname{JPEG}_{Q}(I)(x, y) \bigr|$$
*Theory*: If an unmodified image is at one uniform compression level, re-saving produces smooth residual noise tied to edge complexity (`high-frequency edges always shine brighter in ELA!`), whereas a freshly spliced region compressed at a different `Q` may diverge.

**Three Fatal ELA Misconceptions (`07-06` & `LAB-07-03`):**
1. **Edges Naturally Glow Bright**: White text, tree leaves, brick walls, and sharp skylines always show high ELA error—NOT because they were Photoshopped!
2. **Social Media Re-Encoding Wipes Prior Compression History**: Uploading a doctored photo once or twice to Twitter/WhatsApp re-quantizes the *entire* canvas cleanly to one uniform compression history—making spliced regions blend into low ELA invisibly (**False Negative!**).
3. **Histogram & Re-Save Sensitivity**: Re-saving an authentic PNG as JPEG creates completely normal non-uniform error blocks across flat vs textured zones (**False Positive!**).

> **Rule:** Never cite an ELA rainbow image as "proof of manipulation." Use ELA only as an exploratory highlight for localized further inspection paired with metadata, reverse search, and geometric physics checks.

---

## 3. Biometric Matching Concepts & Limits
Automated facial recognition extracts high-dimensional embedding vectors from detected faces and compares cosine distances against gallery databases. In OSINT:
- **Demographic & Capture Bias**: Off-angle lighting, motion blur, sunglasses, age gaps, and under-represented training demographics shift false-match rates dramatically—especially when searching billion-face web galleries where multiple lookalikes score above threshold (`Base-Rate Fallacy`, `05-09`!).
- **Privacy & Legal Prohibitions**: Scraping personal portraits from open social accounts to build facial recognition profiles violates biometric privacy statutes (`GDPR` special category data, `BIPA`) and OSINT-ATLAS's ethical policy (`ETHICS.md`). OSINT-ATLAS teaches recognition concepts strictly to understand **error bounds and human verification duties**—never implement unknown-person biometric identification tools.

---

## 4. Knowledge Check
1. **A bright red/yellow region highlights sharp white rooftop lettering inside an ELA heatmap of a verified camera photo. Did someone alter the sign?**
   - *Answer*: Not necessarily—high-frequency sharp contrast edges naturally accumulate larger DCT quantization residuals under re-compression than smooth flat sky.
2. **Why does uploading a spliced composite image through two social messaging apps blind ELA detection?**
   - *Answer*: Multi-pass platform re-encoding re-quantizes the whole image uniformly at the latest quality grid, erasing differential compression levels between spliced and original patches.

---

## 5. Key Takeaways & References
- Trust multi-clue convergence (shadow geometry + reflections + reverse search + metadata) over standalone pixel heatmaps.
- State explicit uncertainty whenever pixel-level clues remain inconclusive (`LAB-07-03`).

**References:**
- `M07-REF-01`: JPEG Quantization & Compression Effects
- `M07-REF-17`: Berkeley Protocol Ch. 6 (Visual Media Verification)

**Next Recommended Lesson:** [07-07: Video Architecture, Codecs, and Containers](07-07-video-architecture-codecs-and-containers.md)
