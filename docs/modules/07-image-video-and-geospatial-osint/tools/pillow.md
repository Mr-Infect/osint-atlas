# Tool Guide: Pillow (`PIL`)

- **Official Documentation:** https://pillow.readthedocs.io/
- **License:** HPND (Historical Permission Notice and Disclaimer, MIT-like) | **Last Verified:** `2026-12-17`
- **Associated Labs:** `LAB-07-01`..`07-03` (heavy optional Python library; stdlib `osint-phash` & `osint-img-meta` work without it)

## 1. Purpose & Architecture
Pillow is Python's standard high-level raster library wrapping C codecs (`libjpeg`, `zlib`, `libwebp`). Used inside custom Python scripts for `Image.open()`, EXIF extraction (`img.getexif()`), lossless cropping/resizing (`Image.Resampling.LANCZOS`), and computing `ImageChops.difference()` for ELA/residual checks.

```python
# Standard Pillow pattern vs zero-dep OSINT-ATLAS CLI (`osint-phash`):
# from PIL import Image, ImageChops
# img = Image.open("photo.jpg")
# exif = img.getexif()  # Reads IFD0; use exif.get_ifd(0x8769) for ExifIFD!
```

## 2. Common Mistakes & Limits
- **`DecompressionBombWarning` / ZIP Bombs**: Untrusted OSINT PNGs/JPEGs can declare huge dimensions (`100000x100000`) trying to crash 4 GB laptops (`OOM`)! Always cap `Image.MAX_IMAGE_PIXELS` explicitly!
- Calling `img.save()` strips EXIF silently unless `exif=img.info.get("exif")` is passed; and `getexif()` misses Adobe XMP XML (`osint-img-meta` parses XMP directly).
