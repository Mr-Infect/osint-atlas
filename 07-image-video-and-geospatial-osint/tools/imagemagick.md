# Tool Guide: ImageMagick (`convert` / `identify` / `magick`)

- **Official Documentation:** https://imagemagick.org/
- **License:** ImageMagick License (Apache-2.0-compatible) | **Last Verified:** `2026-12-17`
- **Host Status:** Verified installed (`/usr/bin/convert`) | **Associated Labs:** `LAB-07-02`, `LAB-07-03`, `LAB-07-05`

## 1. Purpose & Architecture
CLI raster processor supporting lossless/lossy format conversion, resizing, cropping, histogram statistics, grayscale binarization before OCR, and synthetic distortion generation for hash threshold testing.

```bash
# Command Type: Local processing (tested on host /usr/bin/convert)
# Inspect image dimensions, color channels, depth, and compression metadata safely:
identify -verbose synthetic.png | head -n 25
# Preprocess low-contrast screenshot before Tesseract OCR (3x upscale + grayscale + Otsu-style contrast):
convert scan_crop.png -resize 300% -colorspace Gray -normalize ocr_ready.png
```

## 2. Limitations & Common Pitfalls
- **In-Place Overwrite Hazard**: Always output to a **new filename** rather than running `mogrify` directly over raw collected evidence—keep raw bytes hashed (`07-01`).
- Default `-quality` saves change JPEG quantization tables unless specified cleanly; use PNG for lossless intermediate OCR steps.
