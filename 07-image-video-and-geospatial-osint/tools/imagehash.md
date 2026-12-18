# Tool Guide: ImageHash (`imagehash`)

- **Official Repository:** https://github.com/JohannesBuchner/imagehash
- **License:** BSD 2-Clause License | **Last Verified:** `2026-12-17`
- **Associated Labs:** `LAB-07-02` (implemented standalone cleanly via `osint-phash` & `osint-img-dup`)

## 1. Purpose & Internal Algorithms
`imagehash` computes perceptual 64-bit hashes returning `ImageHash` objects supporting direct subtraction (`h1 - h2` = integer Hamming distance):
- `imagehash.average_hash(img)` (`aHash`)
- `imagehash.dhash(img)` (`dHash`, gradient transitions)
- `imagehash.phash(img)` (2D DCT low-frequency `pHash`)
- `imagehash.crop_resistant_hash(img)` (segments sub-regions for partial crop resilience)

```bash
# Command Type: Local processing (verified offline OSINT-ATLAS equivalent on pure-Python PNG/BMP/PPM)
.venv/bin/osint-phash sample.png --json
```

## 2. Limitations & When NOT to Use
- **Low-Texture Collisions**: Flat skies, monochrome slides, and blank documents map to `0x0000...` or repetitive bands causing high False Positives (`07-04`).
- **Rotation/Mirror Failure**: Horizontal flips invert `dHash`/`pHash` bit positions—always test mirrored variants when suspecting repost evasion.
