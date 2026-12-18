# Tool Guide: USGS EarthExplorer

- **Official Portal / Docs:** https://www.usgs.gov/ (EROS Center Help & User Guides)
- **Data Policy:** Core USGS/Landsat & SRTM datasets reside in the **U.S. Public Domain** (`17 U.S.C. § 105`; check individual third-party collections for exceptions) | **Last Verified:** `2026-12-17`
- **Associated Labs:** `LAB-07-07`

## 1. Purpose & Historical Value
Global search and download portal for **Landsat 1–9 (`1972–present`)**, **SRTM Digital Elevation Models (`30m`)**, and aerial orthoimagery—essential for multi-decade environmental, coastal, reservoir, and urban growth baselines pre-dating modern commercial constellations.

## 2. Practical Limits
- `30m` multispectral resolution (`15m` Landsat 8/9 panchromatic) limits fine architectural detail; cloud cover masks (`QA_PIXEL`) must be screened before running multi-decade NDVI trends. Full bulk downloads require a free USGS EROS account.
