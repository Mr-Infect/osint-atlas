# Case Study 07-03: Environmental Change Analysis Using Historical Satellite Imagery

**Case ID:** `CS-07-03` | **Status:** Synthetic Educational Scenario | **Related Labs:** `07-15`, `LAB-07-07`

---

## 1. Background & Intelligence Requirements
Municipal watershed monitors investigated complaints alleging widespread summer deforestation and reservoir drainage inside `Cedar Basin Monitoring Zone` between **July 2025** and **July 2026**.
- **PIR-01**: Measure persistent canopy loss and water-extent changes cleanly without misclassifying seasonal harvest or temporary cloud shadows.

## 2. Investigation Scope, Evidence & Methodology
- Anniversary-matched `10m` synthetic optical bands (`Red B4`, `NIR B8`) with explicit cloud-mask layer (`sentinel_t1_20250715.json` vs `sentinel_t2_20260715.json`), evaluated via float **NDVI** and `Delta NDVI` (`osint-raster compare`).

## 3. Technical Reasoning & Alternative Explanations
- **Quantitative Results**: Masking the `2` persistent cloud pixels (`valid_pixels = 34`), basin mean NDVI dropped from `~0.47` to `~0.27` (`mean_delta_ndvi < -0.15`), concentrated tightly in **`10` contiguous cells** switching cleanly from healthy canopy (`NDVI ~ +0.76`) to bare soil/pad (`NDVI ~ +0.04`).
- **Reservoir Check**: Open water pixels (`NDVI < 0.0`) remained unchanged across `t1` and `t2`, **falsifying** rumors of full reservoir drainage!
- **Alternative Explanations Checked**: Same-month anniversary selection (`July 15` vs `July 15`) rules out seasonal winter dormancy, while excluding `cloud_mask == 1` pixels avoids cloud-shadow NDVI false drops. Ground-inspection/higher-resolution validation remains necessary to distinguish legal municipal utility clearing from unauthorized logging!

## 4. Findings, Confidence & Lessons Learned
- **Verdict (`Moderate–High Confidence`)**: Localized `10`-pixel canopy-clearing footprint confirmed (`July 2025 -> July 2026`); rumors of widespread watershed collapse or reservoir drying are **not supported**.
- **Lesson**: Always enforce `float` band math (`avoiding uint16 underflow`), seasonal parity, and cloud masking before reporting environmental change metrics.

**References:**
- `M07-REF-14`: Copernicus Browser & Sentinel-2 Policy
- `M07-REF-15`: USGS EarthExplorer / Landsat Docs
