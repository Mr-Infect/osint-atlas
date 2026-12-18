# Lesson 07-15: Satellite Imagery and Remote Sensing

**Lesson ID:** `07-15` | **Estimated Duration:** 90 minutes | **Prerequisites:** `07-13`, `07-14`

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Contrast **passive optical/multispectral sensors** (**Sentinel-2**, **Landsat 8/9**) with **active Synthetic Aperture Radar (`SAR`, Sentinel-1)** across cloud/night visibility and interpretation.
2. Define **Spatial (`GSD`)**, **Spectral**, **Temporal (`revisit`)**, and **Radiometric** resolution metrics and explain **orthorectification** using DEMs.
3. Compute **NDVI** and **NDWI** spectral band ratios manually and interpret multi-date environmental changes (`flooding`, `vegetation stress`, `construction clearing`).
4. Locate free public civilian Earth observation archives cleanly (**Copernicus Browser**, **USGS EarthExplorer**, **NASA Earthdata**, **OpenStreetMap**).

---

## 1. Passive Optical vs. Active SAR Sensors

| Sensor Modality | Physical Mechanism | Free Public Programs | Key Strength & Key Limitation |
|---|---|---|---|
| **Optical / Multispectral** | Passive reflected solar energy (`Visible + NIR + SWIR`) | **ESA Sentinel-2** (`10m` GSD, 5-day revisit); **USGS Landsat 8/9** (`30m` / `15m pan`, 16-day / 8-day combined) | Intuitive visual colors + plant/water chemistry; **blinded by clouds, smoke, and darkness!** |
| **Synthetic Aperture Radar (`SAR`)** | Active microwave pulses (`C-band` / `X-band`) measuring backscatter intensity | **ESA Sentinel-1** (`~5–20m` open policy) | **Sees through dense clouds, smoke, and night!** Smooth standing floodwater looks jet-black (specular bounce away); urban steel corners glow bright; non-intuitive geometry (`layover`/`foreshortening`). |

---

## 2. Four Resolution Axes & Orthorectification
1. **Spatial (`GSD`)**: Ground width per pixel (`10m` Sentinel-2 detects road corridors, reservoirs, quarries, and deforestation blocks—*not* individual license plates or people!).
2. **Spectral**: Wavelength bands sampled (`Red B4`, `Green B3`, `Blue B2`, `Near-Infrared B8`, `SWIR B11/B12`).
3. **Temporal (`Revisit`)**: Days between overhead acquisitions over identical latitude (`5` days for twin Sentinel-2A/2B vs daily commercial constellations).
4. **Radiometric**: Quantization bit depth (`12-bit` reflectance on Sentinel-2 vs `8-bit` RGB web previews!).

**Georeferencing vs. Orthorectification:** Off-nadir satellite photos tilt tall buildings/hills outward relative to nadir (**relief displacement**). **Orthorectification** projects pixels across a **Digital Elevation Model (`DEM`, e.g. SRTM)** so true ground positions align cleanly onto map streets.

---

## 3. Spectral Indices: NDVI & False-Color Analysis
Healthy green chlorophyll absorbs **Red** light for photosynthesis while leaf cell structure reflects **Near-Infrared (`NIR`)** strongly:
$$\text{NDVI} = \frac{\text{NIR} - \text{Red}}{\text{NIR} + \text{Red}} \in [-1.0, +1.0]$$

### Worked Pixel Calculation (`LAB-07-07`)
- **Pixel 1 (Healthy Forest Parcel)**: $\text{Red} = 0.06$, $\text{NIR} = 0.44$ -> $\text{NDVI} = \frac{0.44 - 0.06}{0.44 + 0.06} = \frac{0.38}{0.50} = \mathbf{+0.76}$
- **Pixel 2 (Cleared Construction Pad)**: $\text{Red} = 0.25$, $\text{NIR} = 0.28$ -> $\text{NDVI} = \frac{0.03}{0.53} = \mathbf{+0.057}$
- **Pixel 3 (Reservoir / Flooded Plain)**: $\text{Red} = 0.12$, $\text{NIR} = 0.04$ -> $\text{NDVI} = \frac{-0.08}{0.16} = \mathbf{-0.50}$

*Caution — Seasonal Confounding*: Comparing a dry winter scene (`January`) against peak green summer (`July`) naturally drops $\Delta\text{NDVI}$ dramatically—**always compare anniversary dates (`same season/month across years`)** and mask out cloud shadows (`false low values!`) before concluding deforestation or drought!

---

## 4. Public Civilian Repositories & Ethical Scope
- **Copernicus Data Space Ecosystem / Browser**: Free open Sentinel-1 (`SAR`), Sentinel-2 (`10m` MSI), and Sentinel-5P atmospheric telemetry (`documentation.dataspace.copernicus.eu`).
- **USGS EarthExplorer / NASA Earthdata**: Free public-domain multi-decade Landsat (`1972–present`), SRTM DEM elevation tiles, and MODIS fire/thermal hotspots.
- **Strict Scope**: Environmental disaster response, flood extent, coastal erosion, agricultural drought, and infrastructure verification—never live military targeting or personal surveillance.

---

## 5. Knowledge Check
1. **Flood emergency monitors need to map standing inundation under three days of uninterrupted hurricane cloud cover. Which public mission succeeds where Sentinel-2 optical imagery fails?**
   - *Answer*: **Sentinel-1 SAR** (active microwave radar penetrates dense clouds cleanly, showing smooth floodwaters as dark low-backscatter zones).
2. **Comparing July 2025 vs December 2025 NDVI over temperate farmland shows a `-0.45` drop. Does this prove illegal land clearing?**
   - *Answer*: No—normal winter crop harvest/dormancy drops NDVI seasonally; compare `July 2025` vs `July 2026` (and visually inspect true-color bands) to verify persistent structural land-cover change.

---

## 6. Key Takeaways & References
- Combine `Optical/NDVI` chemistry with `SAR` cloud-piercing radar cleanly on public Copernicus & USGS portals.
- Control for seasonal cycles, `GSD` detection limits, and cloud shadows in every change-detection audit.

**References:**
- `M07-REF-14`: Copernicus Browser Documentation (https://documentation.dataspace.copernicus.eu/Applications/Browser.html)
- `M07-REF-15`: USGS EarthExplorer & Landsat Docs (https://www.usgs.gov/)

**Next Recommended Lesson:** [07-16: Landmark and Environmental Verification](07-16-landmark-and-environmental-verification.md)
