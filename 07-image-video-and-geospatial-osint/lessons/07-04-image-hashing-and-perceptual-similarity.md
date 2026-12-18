# Lesson 07-04: Image Hashing and Perceptual Similarity

**Lesson ID:** `07-04` | **Estimated Duration:** 90 minutes | **Prerequisites:** `07-02`

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Contrast **cryptographic hashes (`SHA-256`)** (avalanche property, exact binary duplicate check) with **perceptual similarity hashes** (`aHash`, `dHash`, `pHash`).
2. Compute **64-bit `aHash` and `dHash`** manually on small matrices and measure similarity via **Hamming distance ($d_H$)**.
3. Explain **2D DCT `pHash`** and **ORB local keypoint features** (surviving heavy crops & rotation where global hashes break!).
4. Calibrate $d_H$ acceptance thresholds empirically using synthetic transform suites (`Q=50`, `50%` resize, `15%` crop, grayscale shift) measuring precision/recall tradeoffs.

---

## 1. Cryptographic vs. Perceptual Hashing
Suppose a viral image is saved as `orig.png`, uploaded (`Q=75` JPEG), and resized `1200 -> 800 px`.
- **`SHA-256`**: Fails **100%** of cross-format deduplication—changing one EXIF byte flips ~50% of all `256` output bits! Use `SHA-256` strictly for chain-of-custody proof and *byte-exact* cache hits.
- **Perceptual Hashes (`64-bit`)**: Extract coarse structural essence so minor re-encoding leaves most bits unchanged, quantified by **Hamming distance**:
  $$d_H(h_1, h_2) = \operatorname{popcount}(h_1 \oplus h_2) \in [0, 64]$$

---

## 2. Three Perceptual Hash Algorithms Compared

### A. Average Hash (`aHash`)
1. Convert image to grayscale and downsample to $8 \times 8$ (`64` pixels).
2. Compute mean intensity $\mu = \frac{1}{64}\sum p_i$.
3. Bit $i = 1$ if $p_i \ge \mu$ else $0$ -> 64-bit integer (`16` hex chars).
*Weakness*: Vulnerable to global gamma/brightness changes or uniform low-contrast scenes where minor quantization noise flips pixels near $\mu$.

### B. Difference Hash (`dHash`)
1. Downsample grayscale to **$9 \times 8$** (`width=9`, `height=8`).
2. For each of 8 rows, compare adjacent horizontal pixels: bit $= 1$ if $p_{y, x} < p_{y, x+1}$ else $0$ -> `8 x 8 = 64` bits!
*Strength*: Very fast and invariant to uniform brightness offsets ($p + 20$ preserves $p_x < p_{x+1}$ cleanly!).

### C. Perceptual Hash (`pHash`, DCT-based)
1. Downsample grayscale to $32 \times 32$.
2. Compute the 2D **Discrete Cosine Transform** $C(u, v)$.
3. Retain only the top-left $8 \times 8$ low-frequency coefficients (excluding DC term $C(0,0)$ or thresholding all 64 against median $m$).
4. Bit $= 1$ if $C(u,v) > m$ else $0$.
*Strength*: Most robust global hash against JPEG quality drops, moderate watermarking, and mild aspect scaling.

### Manually Worked 4x2 `dHash` Mini-Example
Suppose a $3 \times 2$ grayscale block (`width=3 -> 2 horizontal diffs per row, 4 bits total`) has row intensities:
- Row 0: `[10, 40, 20]` -> `10 < 40` (**1**), `40 < 20` (**0**)
- Row 1: `[50, 50, 90]` -> `50 < 50` (**0**), `50 < 90` (**1**)
Resulting binary string = `1001` (`0x9`). Suppose a compressed copy shifts Row 1 slightly to `[50, 52, 90]` -> `1101` (`0xD`). Hamming distance: `1001 XOR 1101 = 0100` -> **$d_H = 1$ bit** (`75%`–`85%` similarity -> clear perceptual candidate!).

---

## 3. Where Global Perceptual Hashes Break -> Local ORB Keypoints
- **Heavy Cropping (`> 25%`) & `90°` Rotation**: Global $8 \times 8$ grids misalign pixel blocks completely, causing $d_H$ to explode from `2` up to `28+` (**False Negative!**).
- **Solution**: Extract local scale- and rotation-invariant keypoints such as **ORB (`Oriented FAST and Rotated BRIEF`)** in OpenCV, matching distinct corner descriptors cleanly even inside a sub-crop!

---

## 4. Calibrating Thresholds & Avoiding Attribution Overreach
| Hamming Distance ($d_H / 64$) | Typical Empirical Interpretation | Required Analyst Check |
|---|---|---|
| `0`–`5` | Near-exact structural match (likely resize/recompression) | Still verify whether a small localized text/object edit happened inside the image! |
| `6`–`12` | Candidate match (crop, watermark, or distinct scene with similar horizon!) | Mandatory side-by-side human inspection; high FP risk on blank skies/seascapes |
| `> 15` | Structurally dissimilar globally | Check inverted/cropped variants with ORB or tile hashes before discarding |

**Critical Rule**: Finding `dHash` distance `0` between two images proves *structural visual near-equivalence*, **never** who owns copyright or which file came first! (`CS-07-01`).

```bash
# Command Type: Local processing (verified via osint-phash CLI in LAB-07-02)
.venv/bin/python -c '
# Quick Hamming calculation pattern on two 64-bit hashes:
h1 = 0x8f373714e4c4c000
h2 = 0x8f373714e4c4c003
print("Hamming distance:", (h1 ^ h2).bit_count())
'
```

---

## 5. Knowledge Check
1. **Why can two totally unrelated desert horizon photographs produce `aHash` Hamming distance `<= 4`?**
   - *Answer*: Both share uniform horizontal sky-bright / sand-dark intensity bands at $8 \times 8$ resolution, demonstrating why low-texture images create perceptual hash false positives!
2. **Which transformation defeats global 64-bit `aHash`/`pHash` fastest while remaining detectable via OpenCV ORB keypoints?**
   - *Answer*: Substantial off-center cropping or `90°`/`180°` rotation, which misaligns fixed $8 \times 8$ spatial grids.

---

## 6. Key Takeaways & References
- Use `SHA-256` for binary evidence custody; use `dHash`/`pHash` + Hamming calibration for recompression/resize deduplication; inspect crops with local keypoints.
- Similarity hashes prioritize human review candidates cleanly; they never replace visual comparison.

**References:**
- `M07-REF-03`: ImageHash (`JohannesBuchner/imagehash`, https://github.com/JohannesBuchner/imagehash)

**Next Recommended Lesson:** [07-05: Reverse Image Search Methodology](07-05-reverse-image-search-methodology.md)
