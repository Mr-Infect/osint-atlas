# Tool Guide: Matplotlib

- **Official Documentation:** https://matplotlib.org/stable/
- **License:** PSF-based / Matplotlib License (Open-source BSD-compatible) | **Last Verified:** `2026-12-17`
- **Associated Module & Labs:** Module 06 (`06-06`, `06-13`), `LAB-06-02`

## 1. Purpose & Investigative Applications
Matplotlib produces crisp, reproducible, **100% offline vector (`SVG`/`PDF`) and raster (`PNG`) charts**: activity timelines showing burst z-scores, 24-hour UTC diurnal heatmaps, degree log-log CCDFs, and precision-recall tradeoffs without needing web servers or external JavaScript CDNs.

## 2. Charting Integrity Guidelines (Avoid Misleading Visuals)
- Always start bar/volume Y-axes at **`0`** unless explicitly annotated; truncated Y-axes exaggerate routine noise into artificial crises.
- Label **UTC timezone** on every timeline axis and mark **data collection gaps / API rate caps** transparently with shaded regions (`axvspan`).
- **Offline Stdlib Alternative**: `osint-temporal` emits lightweight clean standalone **SVG timelines** with zero Matplotlib dependency on minimal setups.
