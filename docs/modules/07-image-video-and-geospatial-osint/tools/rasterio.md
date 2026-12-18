# Tool Guide: Rasterio

- **Official Repository / Docs:** https://github.com/rasterio/rasterio
- **License:** BSD 3-Clause License | **Last Verified:** `2026-12-17`
- **Associated Labs:** `LAB-07-07` (`osint-raster` provides zero-dep NDVI & raster grid comparison offline)

## 1. Purpose & Windowed Reading (`4–8 GB RAM`)
Clean Pythonic NumPy interface atop GDAL for reading multi-band GeoTIFFs (`Sentinel-2 B4/B8`), affine pixel-to-map transforms (`src.transform`), CRS checks (`src.crs`), and masked windowed subsets (`Window(col, row, w, h)` so 100 MB satellite scenes never overload 4 GB laptops!).

## 2. Numerical Watchout
- Satellite reflectance bands (`uint16` `0..10000`) require `astype("float32")` **before** computing `(nir - red) / (nir + red)`! Dividing `uint16` arrays directly underflows `nir - red < 0` to `65535` unsigned integers, corrupting NDVI completely! Guard `nir + red == 0` with `np.where` or small epsilon cleanly.
