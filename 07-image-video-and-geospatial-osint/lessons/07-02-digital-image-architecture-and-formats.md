# Lesson 07-02: Digital Image Architecture and Formats

**Lesson ID:** `07-02` | **Estimated Duration:** 90 minutes | **Prerequisites:** `07-01`, Module 04 (`04-04`)

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Contrast **raster pixel grids** (`width x height x channels`, bit depth, `RGB`/`RGBA`/`YCbCr`) with **vector graphics** (`SVG` XML paths).
2. Explain **lossless PNG/TIFF** compression internals (`magic bytes`, `IHDR`/`IDAT`/`tEXt` chunks, `DEFLATE`) vs **lossy JPEG (`ITU-T T.81`)** architecture (`YCbCr`, `4:2:0` chroma subsampling, `8x8` Discrete Cosine Transform, quantization tables, Huffman coding).
3. Explain **WebP** (`RIFF`/`VP8`/`VP8L`) and camera **RAW** (`DNG`/`CR3`/`NEF` Bayer sensor dumps) roles in provenance audits.
4. Predict how **resizing/interpolation** (`nearest`, `bilinear`, `bicubic`), **cropping**, and **recompression** alter pixel histograms and quantization artifacts.

---

## 1. Raster Pixel Grids vs. Vector Descriptions
- **Raster Image**: Discrete 2D array of samples (`H x W`). A 24-bit color image stores 8 bits (`0..255`) per **Red, Green, Blue (`RGB`)** channel (32-bit adds **Alpha** opacity `RGBA`). High-end editorial/medical imagery uses 16-bit channels (`0..65535`).
- **Vector Image (`SVG`, `PDF` paths)**: Mathematical curves, polygons, and text styling scaled infinitely without pixelation (`07-02` architecture SVGs).
- **Color Histograms**: Frequency counts $h_c(k)$ of intensities $k \in [0, 255]$ across channel $c$. Aggressive contrast clipping or histogram gaps ("comb spikes" after stretching 8-bit levels) hint at post-processing, though camera HDR and platform auto-enhancement create them organically too!

---

## 2. Inside PNG vs. JPEG Compression

### Lossless PNG Structure (`\x89PNG\r\n\x1a\n`)
PNG encodes exact pixel arrays cleanly in typed **chunks** (`Length | 4-byte Type | Data | CRC32`):
- `IHDR`: Width, height, bit depth, color type (`2`=RGB, `6`=RGBA).
- `IDAT`: `zlib/DEFLATE`-compressed scanlines pre-filtered (`Sub`, `Up`, `Paeth`) for redundancy.
- `tEXt` / `zTXt` / `iTXt` / `eXIf`: Optional textual or EXIF metadata blocks. Notice PNG contains **no quantization grid**—resaving a PNG losslessly yields identical pixels every time (unless bit depth or color palette changes).

### Lossy JPEG Pipeline (`0xFFD8` SOI ... `0xFFD9` EOI)
```
[RGB Pixels] -> [Convert to YCbCr (Luma Y + Chroma Cb/Cr)]
                      |
               [4:2:0 Subsampling] (Downsamples Cb/Cr 2x2; human eye less chroma-sensitive)
                      |
               [Split into 8x8 Blocks -> 2D Forward DCT] (Concentrates smooth gradients top-left)
                      |
               [Divide by 8x8 Quantization Matrix Q & Round!]  <-- PERMANENT LOSS HERE!
                      |
               [Zig-Zag Scan + Run-Length + Huffman Coding -> SOF0/DQT/SOS Segments]
```

**Why OSINT Analysts Must Understand `8x8` DCT Quantization:**
1. **Quantization Tables (`DQT` markers)** trade fidelity for file size: high quality (`Q=95`) uses small divisors; aggressive web thumbnails (`Q=60`) zero out high-frequency AC terms, creating visible **8x8 blocking** and **ringing** around sharp text/signage edges!
2. **Double-Compression Signature**: If an original `Q=95` photo is cropped cleanly *on an `8x8` boundary* vs shifted mid-block and re-saved at `Q=80`, DCT histograms exhibit periodicity differences—**but** uploading any authentic photo to messaging apps also triggers recompression!

---

## 3. WebP, TIFF & Camera RAW
- **TIFF**: Flexible tagged format supporting lossless `LZW`/`ZIP` or multi-page geospatial **GeoTIFF** (`07-15`).
- **WebP (`RIFF....WEBP`)**: Google's modern container supporting lossy (`VP8`), lossless (`VP8L`), animation, and alpha transparency (~25–34% smaller than JPEG at similar perceptual quality); heavily used by CDNs (`WhatsApp`/`web scrapers`).
- **Camera RAW (`DNG`, `CR3`, `NEF`)**: Stores minimally processed **Bayer mosaic sensor counts** before demosaicing, white balance, and JPEG quantization—extremely valuable when available (`rare` on public social feeds, strong evidence of primary capture!).

---

## 4. Transformation Impact on Evidence
- **Resizing & Interpolation**: Downscaling averages blocks via **bilinear** or **bicubic/Lanczos** filters, smoothing high-frequency sensor noise and destroying fine background license-plate/sign lettering irreversibly (**you cannot "CSI enhance" destroyed information!**).
- **Cropping**: Removes contextual background cues (sky/sun angle, neighboring buildings) and shifts 8x8 block origins.

```bash
# Command Type: Local processing (inspect PNG header & convert via ImageMagick / Python stdlib)
.venv/bin/python -c '
import struct, pathlib
# Inspect PNG magic & IHDR directly from binary bytes cleanly
png = pathlib.Path("02-privacy-and-operational-security/labs/lab-02-05-document-metadata-and-safe-handling/fixtures")
# Minimal standalone header parser pattern:
sig = b"\x89PNG\r\n\x1a\n"
print("PNG signature hex:", sig.hex())
'
```

*(In `osint-img-meta`, we parse PNG `IHDR`/`tEXt`/`eXIf` and JPEG `SOF0`/`APP1` segments cleanly with pure Python!)*

---

## 5. Knowledge Check
1. **At which exact mathematical stage of the JPEG pipeline does irreversible loss occur?**
   - *Answer*: Dividing 2D DCT coefficients by the Quantization Matrix (`DQT`) and rounding to integers (alongside `4:2:0` chroma subsampling).
2. **Why can a photo's resolution not simply be "enhanced" back after a 400px thumbnail downscale to read tiny street text?**
   - *Answer*: Interpolation (`bilinear`/`bicubic`) averages neighboring pixels irreversibly, obeying data-processing information loss—no algorithmic sharpening reconstructs destroyed high-frequency glyphs without hallucinating guesses.

---

## 6. Key Takeaways & References
- Binary signatures (`\x89PNG`, `0xFFD8`, `RIFF..WEBP`) tell true format regardless of `.jpg` file extensions!
- Always treat aggressive `Q` compression and interpolation blur as physical bounds on readable details.

**References:**
- `M07-REF-01`: ITU-T T.81 JPEG Standard (https://www.w3.org/Graphics/JPEG/itu-t81.pdf)

**Next Recommended Lesson:** [07-03: Image Metadata and EXIF Analysis](07-03-image-metadata-and-exif-analysis.md)
