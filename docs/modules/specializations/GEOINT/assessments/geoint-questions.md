# GEOINT Specialization Assessment (Geospatial Intelligence)

Total verified original practice questions: **30**.
Run interactively via CLI: `.venv/bin/osint-exam --module SPEC-GEOINT --count 10`.

## 1. `SPEC-GEOINT-Q001` (SPEC-GEOINT | beginner)

[GEOINT Foundation #1] Why must analysts track EPSG identifiers (e.g., `EPSG:4326` vs `EPSG:3857`) before computing distance buffers?

- **A**: Web Mercator (`EPSG:3857`) introduces severe high-latitude area/distance inflation compared to ellipsoidal WGS84 (`EPSG:4326`).
- **B**: WGS84 ignores latitude signs in the Southern Hemisphere.
- **C**: UTM zones cannot represent coastlines.
- **D**: GeoJSON supports only integer degree coordinates.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Web Mercator (`EPSG:3857`) introduces severe high-latitude area/distance inflation compared to ellipsoidal WGS84 (`EPSG:4326`). [GEOINT-01].

    - **Why B is incorrect**: Incorrect: 'WGS84 ignores latitude signs in the Southern Hemisphere.' conflicts with GEOINT standards (GEOINT-01).
    - **Why C is incorrect**: Incorrect: 'UTM zones cannot represent coastlines.' conflicts with GEOINT standards (GEOINT-01).
    - **Why D is incorrect**: Incorrect: 'GeoJSON supports only integer degree coordinates.' conflicts with GEOINT standards (GEOINT-01).

## 2. `SPEC-GEOINT-Q002` (SPEC-GEOINT | beginner)

[GEOINT Foundation #2] What distinguishes Synthetic Aperture Radar (SAR) from optical Sentinel-2 multispectral imagery?

- **A**: Optical imagery always achieves 10 cm resolution freely.
- **B**: Active microwave SAR penetrates cloud cover and captures day/night backscatter independent of solar illumination.
- **C**: SAR measures thermal leaf moisture exclusively.
- **D**: Cloud masking converts JPEG photos into SAR SLC products.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Active microwave SAR penetrates cloud cover and captures day/night backscatter independent of solar illumination. [GEOINT-02].

    - **Why A is incorrect**: Incorrect: 'Optical imagery always achieves 10 cm resolution freely.' conflicts with GEOINT standards (GEOINT-02).
    - **Why C is incorrect**: Incorrect: 'SAR measures thermal leaf moisture exclusively.' conflicts with GEOINT standards (GEOINT-02).
    - **Why D is incorrect**: Incorrect: 'Cloud masking converts JPEG photos into SAR SLC products.' conflicts with GEOINT standards (GEOINT-02).

## 3. `SPEC-GEOINT-Q003` (SPEC-GEOINT | beginner)

[GEOINT Foundation #3] What does negative NDVI (`(NIR - Red) / (NIR + Red)`) typically indicate in environmental remote sensing?

- **A**: Explosive forest canopy growth.
- **B**: Exact underground utility pipeline ownership.
- **C**: Water bodies, barren artificial surfaces, clouds, or snow rather than dense photosynthesizing vegetation.
- **D**: Corrupted GeoTIFF byte endianness.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Water bodies, barren artificial surfaces, clouds, or snow rather than dense photosynthesizing vegetation. [GEOINT-02].

    - **Why A is incorrect**: Incorrect: 'Explosive forest canopy growth.' conflicts with GEOINT standards (GEOINT-02).
    - **Why B is incorrect**: Incorrect: 'Exact underground utility pipeline ownership.' conflicts with GEOINT standards (GEOINT-02).
    - **Why D is incorrect**: Incorrect: 'Corrupted GeoTIFF byte endianness.' conflicts with GEOINT standards (GEOINT-02).

## 4. `SPEC-GEOINT-Q004` (SPEC-GEOINT | beginner)

[GEOINT Foundation #4] When geolocating historical civilian infrastructure, why verify across multiple seasonal/historical archives?

- **A**: Historical Google Earth imagery always lists exact street addresses.
- **B**: UTM projection reverses North/South hemisphere coordinates yearly.
- **C**: NDWI measures concrete age accurately.
- **D**: Shadow shifts, deciduous canopy changes, and construction timelines rule out false matches from transient shadows or lookalike roofs.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Shadow shifts, deciduous canopy changes, and construction timelines rule out false matches from transient shadows or lookalike roofs. [GEOINT-03].

    - **Why A is incorrect**: Incorrect: 'Historical Google Earth imagery always lists exact street addresses.' conflicts with GEOINT standards (GEOINT-03).
    - **Why B is incorrect**: Incorrect: 'UTM projection reverses North/South hemisphere coordinates yearly.' conflicts with GEOINT standards (GEOINT-03).
    - **Why C is incorrect**: Incorrect: 'NDWI measures concrete age accurately.' conflicts with GEOINT standards (GEOINT-03).

## 5. `SPEC-GEOINT-Q005` (SPEC-GEOINT | beginner)

[GEOINT Foundation #5] Why must spatial joins report boundary alignment and georeferencing positional uncertainty?

- **A**: Sub-pixel shifts between un-orthorectified layers or coarse raster resolution (`10m–30m`) can misassign border features.
- **B**: Shapefiles prohibit floating-point coordinates.
- **C**: Orthorectification strips EXIF cameras permanently.
- **D**: Geodesic Haversine assumes a cube planet model.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Sub-pixel shifts between un-orthorectified layers or coarse raster resolution (`10m–30m`) can misassign border features. [GEOINT-04].

    - **Why B is incorrect**: Incorrect: 'Shapefiles prohibit floating-point coordinates.' conflicts with GEOINT standards (GEOINT-04).
    - **Why C is incorrect**: Incorrect: 'Orthorectification strips EXIF cameras permanently.' conflicts with GEOINT standards (GEOINT-04).
    - **Why D is incorrect**: Incorrect: 'Geodesic Haversine assumes a cube planet model.' conflicts with GEOINT standards (GEOINT-04).

## 6. `SPEC-GEOINT-Q006` (SPEC-GEOINT | beginner)

[GEOINT Foundation #6] Which safety boundary restricts humanitarian and environmental GEOINT within OSINT-ATLAS?

- **A**: Banning NDVI calculation over agricultural floodplains.
- **B**: No military targeting, weapon guidance, live sensitive facility tracking, or exposure of vulnerable refugee/civilian locations.
- **C**: Forbidding QGIS offline package usage.
- **D**: Prohibiting public Copernicus Sentinel archives.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): No military targeting, weapon guidance, live sensitive facility tracking, or exposure of vulnerable refugee/civilian locations. [GEOINT-05].

    - **Why A is incorrect**: Incorrect: 'Banning NDVI calculation over agricultural floodplains.' conflicts with GEOINT standards (GEOINT-05).
    - **Why C is incorrect**: Incorrect: 'Forbidding QGIS offline package usage.' conflicts with GEOINT standards (GEOINT-05).
    - **Why D is incorrect**: Incorrect: 'Prohibiting public Copernicus Sentinel archives.' conflicts with GEOINT standards (GEOINT-05).

## 7. `SPEC-GEOINT-Q007` (SPEC-GEOINT | intermediate)

[GEOINT Technical #7] Analyzing telemetry for `GEOINT-06`: what distinguishes NDWI (`(Green - NIR) / (Green + NIR)`) in flood and coastal impact workflows?

- **A**: Identifies subsurface fiber optic routes.
- **B**: Replaces coordinate transformations between DMS and Decimal Degrees.
- **C**: Highlights surface water extent changes cleanly before vs after severe storm events.
- **D**: Authenticates camera C2PA manifests automatically.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Highlights surface water extent changes cleanly before vs after severe storm events. [GEOINT-06].

    - **Why A is incorrect**: Incorrect: 'Identifies subsurface fiber optic routes.' conflicts with GEOINT standards (GEOINT-06).
    - **Why B is incorrect**: Incorrect: 'Replaces coordinate transformations between DMS and Decimal Degrees.' conflicts with GEOINT standards (GEOINT-06).
    - **Why D is incorrect**: Incorrect: 'Authenticates camera C2PA manifests automatically.' conflicts with GEOINT standards (GEOINT-06).

## 8. `SPEC-GEOINT-Q008` (SPEC-GEOINT | intermediate)

[GEOINT Technical #8] Analyzing telemetry for `GEOINT-01`: how is UTM zone number calculated mathematically from longitude $\lambda \in [-180, 180)$?

- **A**: `lambda * 10` rounded to nearest odd prime.
- **B**: Absolute value of latitude divided by 15.
- **C**: Cosine similarity between equator and Greenwich.
- **D**: `floor((lambda + 180) / 6) + 1` (each longitudinal zone spanning 6 degrees).

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): `floor((lambda + 180) / 6) + 1` (each longitudinal zone spanning 6 degrees). [GEOINT-01].

    - **Why A is incorrect**: Incorrect: '`lambda * 10` rounded to nearest odd prime.' conflicts with GEOINT standards (GEOINT-01).
    - **Why B is incorrect**: Incorrect: 'Absolute value of latitude divided by 15.' conflicts with GEOINT standards (GEOINT-01).
    - **Why C is incorrect**: Incorrect: 'Cosine similarity between equator and Greenwich.' conflicts with GEOINT standards (GEOINT-01).

## 9. `SPEC-GEOINT-Q009` (SPEC-GEOINT | intermediate)

[GEOINT Technical #9] Analyzing telemetry for `GEOINT-03`: why can cloud shadow mimic surface burn scars or standing water in automated spectral thresholds?

- **A**: Low optical reflectance in visible/NIR bands drops spectral indices ambiguously unless cloud-mask QA bands filter shadows first.
- **B**: Clouds emit active SAR X-band pulses.
- **C**: Burn scars always reflect maximum green wavelengths.
- **D**: Landsat QA bands invert UTM zone numbers.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Low optical reflectance in visible/NIR bands drops spectral indices ambiguously unless cloud-mask QA bands filter shadows first. [GEOINT-03].

    - **Why B is incorrect**: Incorrect: 'Clouds emit active SAR X-band pulses.' conflicts with GEOINT standards (GEOINT-03).
    - **Why C is incorrect**: Incorrect: 'Burn scars always reflect maximum green wavelengths.' conflicts with GEOINT standards (GEOINT-03).
    - **Why D is incorrect**: Incorrect: 'Landsat QA bands invert UTM zone numbers.' conflicts with GEOINT standards (GEOINT-03).

## 10. `SPEC-GEOINT-Q010` (SPEC-GEOINT | intermediate)

[GEOINT Technical #10] Analyzing telemetry for `GEOINT-04`: why provide offline synthetic raster GeoJSON/CSV exercises alongside Copernicus Browser documentation?

- **A**: Copernicus Sentinel data charges per pixel download.
- **B**: Students on low-RAM offline systems or constrained networks can run deterministic spatial math identically without paid accounts.
- **C**: GeoPandas refuses local GeoJSON reading.
- **D**: WGS84 requires persistent remote GPU servers.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Students on low-RAM offline systems or constrained networks can run deterministic spatial math identically without paid accounts. [GEOINT-04].

    - **Why A is incorrect**: Incorrect: 'Copernicus Sentinel data charges per pixel download.' conflicts with GEOINT standards (GEOINT-04).
    - **Why C is incorrect**: Incorrect: 'GeoPandas refuses local GeoJSON reading.' conflicts with GEOINT standards (GEOINT-04).
    - **Why D is incorrect**: Incorrect: 'WGS84 requires persistent remote GPU servers.' conflicts with GEOINT standards (GEOINT-04).

## 11. `SPEC-GEOINT-Q011` (SPEC-GEOINT | intermediate)

[GEOINT Technical #11] Analyzing telemetry for `GEOINT-01`: why must analysts track EPSG identifiers (e.g., `EPSG:4326` vs `EPSG:3857`) before computing distance buffers?

- **A**: WGS84 ignores latitude signs in the Southern Hemisphere.
- **B**: UTM zones cannot represent coastlines.
- **C**: Web Mercator (`EPSG:3857`) introduces severe high-latitude area/distance inflation compared to ellipsoidal WGS84 (`EPSG:4326`).
- **D**: GeoJSON supports only integer degree coordinates.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Web Mercator (`EPSG:3857`) introduces severe high-latitude area/distance inflation compared to ellipsoidal WGS84 (`EPSG:4326`). [GEOINT-01].

    - **Why A is incorrect**: Incorrect: 'WGS84 ignores latitude signs in the Southern Hemisphere.' conflicts with GEOINT standards (GEOINT-01).
    - **Why B is incorrect**: Incorrect: 'UTM zones cannot represent coastlines.' conflicts with GEOINT standards (GEOINT-01).
    - **Why D is incorrect**: Incorrect: 'GeoJSON supports only integer degree coordinates.' conflicts with GEOINT standards (GEOINT-01).

## 12. `SPEC-GEOINT-Q012` (SPEC-GEOINT | intermediate)

[GEOINT Technical #12] Analyzing telemetry for `GEOINT-02`: what distinguishes Synthetic Aperture Radar (SAR) from optical Sentinel-2 multispectral imagery?

- **A**: Optical imagery always achieves 10 cm resolution freely.
- **B**: SAR measures thermal leaf moisture exclusively.
- **C**: Cloud masking converts JPEG photos into SAR SLC products.
- **D**: Active microwave SAR penetrates cloud cover and captures day/night backscatter independent of solar illumination.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Active microwave SAR penetrates cloud cover and captures day/night backscatter independent of solar illumination. [GEOINT-02].

    - **Why A is incorrect**: Incorrect: 'Optical imagery always achieves 10 cm resolution freely.' conflicts with GEOINT standards (GEOINT-02).
    - **Why B is incorrect**: Incorrect: 'SAR measures thermal leaf moisture exclusively.' conflicts with GEOINT standards (GEOINT-02).
    - **Why C is incorrect**: Incorrect: 'Cloud masking converts JPEG photos into SAR SLC products.' conflicts with GEOINT standards (GEOINT-02).

## 13. `SPEC-GEOINT-Q013` (SPEC-GEOINT | intermediate)

[GEOINT Technical #13] Analyzing telemetry for `GEOINT-02`: what does negative NDVI (`(NIR - Red) / (NIR + Red)`) typically indicate in environmental remote sensing?

- **A**: Water bodies, barren artificial surfaces, clouds, or snow rather than dense photosynthesizing vegetation.
- **B**: Explosive forest canopy growth.
- **C**: Exact underground utility pipeline ownership.
- **D**: Corrupted GeoTIFF byte endianness.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Water bodies, barren artificial surfaces, clouds, or snow rather than dense photosynthesizing vegetation. [GEOINT-02].

    - **Why B is incorrect**: Incorrect: 'Explosive forest canopy growth.' conflicts with GEOINT standards (GEOINT-02).
    - **Why C is incorrect**: Incorrect: 'Exact underground utility pipeline ownership.' conflicts with GEOINT standards (GEOINT-02).
    - **Why D is incorrect**: Incorrect: 'Corrupted GeoTIFF byte endianness.' conflicts with GEOINT standards (GEOINT-02).

## 14. `SPEC-GEOINT-Q014` (SPEC-GEOINT | intermediate)

[GEOINT Technical #14] Analyzing telemetry for `GEOINT-03`: when geolocating historical civilian infrastructure, why verify across multiple seasonal/historical archives?

- **A**: Historical Google Earth imagery always lists exact street addresses.
- **B**: Shadow shifts, deciduous canopy changes, and construction timelines rule out false matches from transient shadows or lookalike roofs.
- **C**: UTM projection reverses North/South hemisphere coordinates yearly.
- **D**: NDWI measures concrete age accurately.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Shadow shifts, deciduous canopy changes, and construction timelines rule out false matches from transient shadows or lookalike roofs. [GEOINT-03].

    - **Why A is incorrect**: Incorrect: 'Historical Google Earth imagery always lists exact street addresses.' conflicts with GEOINT standards (GEOINT-03).
    - **Why C is incorrect**: Incorrect: 'UTM projection reverses North/South hemisphere coordinates yearly.' conflicts with GEOINT standards (GEOINT-03).
    - **Why D is incorrect**: Incorrect: 'NDWI measures concrete age accurately.' conflicts with GEOINT standards (GEOINT-03).

## 15. `SPEC-GEOINT-Q015` (SPEC-GEOINT | intermediate)

[GEOINT Technical #15] Analyzing telemetry for `GEOINT-04`: why must spatial joins report boundary alignment and georeferencing positional uncertainty?

- **A**: Shapefiles prohibit floating-point coordinates.
- **B**: Orthorectification strips EXIF cameras permanently.
- **C**: Sub-pixel shifts between un-orthorectified layers or coarse raster resolution (`10m–30m`) can misassign border features.
- **D**: Geodesic Haversine assumes a cube planet model.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Sub-pixel shifts between un-orthorectified layers or coarse raster resolution (`10m–30m`) can misassign border features. [GEOINT-04].

    - **Why A is incorrect**: Incorrect: 'Shapefiles prohibit floating-point coordinates.' conflicts with GEOINT standards (GEOINT-04).
    - **Why B is incorrect**: Incorrect: 'Orthorectification strips EXIF cameras permanently.' conflicts with GEOINT standards (GEOINT-04).
    - **Why D is incorrect**: Incorrect: 'Geodesic Haversine assumes a cube planet model.' conflicts with GEOINT standards (GEOINT-04).

## 16. `SPEC-GEOINT-Q016` (SPEC-GEOINT | intermediate)

[GEOINT Case Scenario #16] During a live fictional audit referencing `GEOINT-05`: which safety boundary restricts humanitarian and environmental GEOINT within OSINT-ATLAS?

- **A**: Banning NDVI calculation over agricultural floodplains.
- **B**: Forbidding QGIS offline package usage.
- **C**: Prohibiting public Copernicus Sentinel archives.
- **D**: No military targeting, weapon guidance, live sensitive facility tracking, or exposure of vulnerable refugee/civilian locations.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): No military targeting, weapon guidance, live sensitive facility tracking, or exposure of vulnerable refugee/civilian locations. [GEOINT-05].

    - **Why A is incorrect**: Incorrect: 'Banning NDVI calculation over agricultural floodplains.' conflicts with GEOINT standards (GEOINT-05).
    - **Why B is incorrect**: Incorrect: 'Forbidding QGIS offline package usage.' conflicts with GEOINT standards (GEOINT-05).
    - **Why C is incorrect**: Incorrect: 'Prohibiting public Copernicus Sentinel archives.' conflicts with GEOINT standards (GEOINT-05).

## 17. `SPEC-GEOINT-Q017` (SPEC-GEOINT | intermediate)

[GEOINT Case Scenario #17] During a live fictional audit referencing `GEOINT-06`: what distinguishes NDWI (`(Green - NIR) / (Green + NIR)`) in flood and coastal impact workflows?

- **A**: Highlights surface water extent changes cleanly before vs after severe storm events.
- **B**: Identifies subsurface fiber optic routes.
- **C**: Replaces coordinate transformations between DMS and Decimal Degrees.
- **D**: Authenticates camera C2PA manifests automatically.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Highlights surface water extent changes cleanly before vs after severe storm events. [GEOINT-06].

    - **Why B is incorrect**: Incorrect: 'Identifies subsurface fiber optic routes.' conflicts with GEOINT standards (GEOINT-06).
    - **Why C is incorrect**: Incorrect: 'Replaces coordinate transformations between DMS and Decimal Degrees.' conflicts with GEOINT standards (GEOINT-06).
    - **Why D is incorrect**: Incorrect: 'Authenticates camera C2PA manifests automatically.' conflicts with GEOINT standards (GEOINT-06).

## 18. `SPEC-GEOINT-Q018` (SPEC-GEOINT | intermediate)

[GEOINT Case Scenario #18] During a live fictional audit referencing `GEOINT-01`: how is UTM zone number calculated mathematically from longitude $\lambda \in [-180, 180)$?

- **A**: `lambda * 10` rounded to nearest odd prime.
- **B**: `floor((lambda + 180) / 6) + 1` (each longitudinal zone spanning 6 degrees).
- **C**: Absolute value of latitude divided by 15.
- **D**: Cosine similarity between equator and Greenwich.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): `floor((lambda + 180) / 6) + 1` (each longitudinal zone spanning 6 degrees). [GEOINT-01].

    - **Why A is incorrect**: Incorrect: '`lambda * 10` rounded to nearest odd prime.' conflicts with GEOINT standards (GEOINT-01).
    - **Why C is incorrect**: Incorrect: 'Absolute value of latitude divided by 15.' conflicts with GEOINT standards (GEOINT-01).
    - **Why D is incorrect**: Incorrect: 'Cosine similarity between equator and Greenwich.' conflicts with GEOINT standards (GEOINT-01).

## 19. `SPEC-GEOINT-Q019` (SPEC-GEOINT | intermediate)

[GEOINT Case Scenario #19] During a live fictional audit referencing `GEOINT-03`: why can cloud shadow mimic surface burn scars or standing water in automated spectral thresholds?

- **A**: Clouds emit active SAR X-band pulses.
- **B**: Burn scars always reflect maximum green wavelengths.
- **C**: Low optical reflectance in visible/NIR bands drops spectral indices ambiguously unless cloud-mask QA bands filter shadows first.
- **D**: Landsat QA bands invert UTM zone numbers.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Low optical reflectance in visible/NIR bands drops spectral indices ambiguously unless cloud-mask QA bands filter shadows first. [GEOINT-03].

    - **Why A is incorrect**: Incorrect: 'Clouds emit active SAR X-band pulses.' conflicts with GEOINT standards (GEOINT-03).
    - **Why B is incorrect**: Incorrect: 'Burn scars always reflect maximum green wavelengths.' conflicts with GEOINT standards (GEOINT-03).
    - **Why D is incorrect**: Incorrect: 'Landsat QA bands invert UTM zone numbers.' conflicts with GEOINT standards (GEOINT-03).

## 20. `SPEC-GEOINT-Q020` (SPEC-GEOINT | intermediate)

[GEOINT Case Scenario #20] During a live fictional audit referencing `GEOINT-04`: why provide offline synthetic raster GeoJSON/CSV exercises alongside Copernicus Browser documentation?

- **A**: Copernicus Sentinel data charges per pixel download.
- **B**: GeoPandas refuses local GeoJSON reading.
- **C**: WGS84 requires persistent remote GPU servers.
- **D**: Students on low-RAM offline systems or constrained networks can run deterministic spatial math identically without paid accounts.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Students on low-RAM offline systems or constrained networks can run deterministic spatial math identically without paid accounts. [GEOINT-04].

    - **Why A is incorrect**: Incorrect: 'Copernicus Sentinel data charges per pixel download.' conflicts with GEOINT standards (GEOINT-04).
    - **Why B is incorrect**: Incorrect: 'GeoPandas refuses local GeoJSON reading.' conflicts with GEOINT standards (GEOINT-04).
    - **Why C is incorrect**: Incorrect: 'WGS84 requires persistent remote GPU servers.' conflicts with GEOINT standards (GEOINT-04).

## 21. `SPEC-GEOINT-Q021` (SPEC-GEOINT | intermediate)

[GEOINT Case Scenario #21] During a live fictional audit referencing `GEOINT-01`: why must analysts track EPSG identifiers (e.g., `EPSG:4326` vs `EPSG:3857`) before computing distance buffers?

- **A**: Web Mercator (`EPSG:3857`) introduces severe high-latitude area/distance inflation compared to ellipsoidal WGS84 (`EPSG:4326`).
- **B**: WGS84 ignores latitude signs in the Southern Hemisphere.
- **C**: UTM zones cannot represent coastlines.
- **D**: GeoJSON supports only integer degree coordinates.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Web Mercator (`EPSG:3857`) introduces severe high-latitude area/distance inflation compared to ellipsoidal WGS84 (`EPSG:4326`). [GEOINT-01].

    - **Why B is incorrect**: Incorrect: 'WGS84 ignores latitude signs in the Southern Hemisphere.' conflicts with GEOINT standards (GEOINT-01).
    - **Why C is incorrect**: Incorrect: 'UTM zones cannot represent coastlines.' conflicts with GEOINT standards (GEOINT-01).
    - **Why D is incorrect**: Incorrect: 'GeoJSON supports only integer degree coordinates.' conflicts with GEOINT standards (GEOINT-01).

## 22. `SPEC-GEOINT-Q022` (SPEC-GEOINT | intermediate)

[GEOINT Case Scenario #22] During a live fictional audit referencing `GEOINT-02`: what distinguishes Synthetic Aperture Radar (SAR) from optical Sentinel-2 multispectral imagery?

- **A**: Optical imagery always achieves 10 cm resolution freely.
- **B**: Active microwave SAR penetrates cloud cover and captures day/night backscatter independent of solar illumination.
- **C**: SAR measures thermal leaf moisture exclusively.
- **D**: Cloud masking converts JPEG photos into SAR SLC products.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Active microwave SAR penetrates cloud cover and captures day/night backscatter independent of solar illumination. [GEOINT-02].

    - **Why A is incorrect**: Incorrect: 'Optical imagery always achieves 10 cm resolution freely.' conflicts with GEOINT standards (GEOINT-02).
    - **Why C is incorrect**: Incorrect: 'SAR measures thermal leaf moisture exclusively.' conflicts with GEOINT standards (GEOINT-02).
    - **Why D is incorrect**: Incorrect: 'Cloud masking converts JPEG photos into SAR SLC products.' conflicts with GEOINT standards (GEOINT-02).

## 23. `SPEC-GEOINT-Q023` (SPEC-GEOINT | intermediate)

[GEOINT Case Scenario #23] During a live fictional audit referencing `GEOINT-02`: what does negative NDVI (`(NIR - Red) / (NIR + Red)`) typically indicate in environmental remote sensing?

- **A**: Explosive forest canopy growth.
- **B**: Exact underground utility pipeline ownership.
- **C**: Water bodies, barren artificial surfaces, clouds, or snow rather than dense photosynthesizing vegetation.
- **D**: Corrupted GeoTIFF byte endianness.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Water bodies, barren artificial surfaces, clouds, or snow rather than dense photosynthesizing vegetation. [GEOINT-02].

    - **Why A is incorrect**: Incorrect: 'Explosive forest canopy growth.' conflicts with GEOINT standards (GEOINT-02).
    - **Why B is incorrect**: Incorrect: 'Exact underground utility pipeline ownership.' conflicts with GEOINT standards (GEOINT-02).
    - **Why D is incorrect**: Incorrect: 'Corrupted GeoTIFF byte endianness.' conflicts with GEOINT standards (GEOINT-02).

## 24. `SPEC-GEOINT-Q024` (SPEC-GEOINT | intermediate)

[GEOINT Case Scenario #24] During a live fictional audit referencing `GEOINT-03`: when geolocating historical civilian infrastructure, why verify across multiple seasonal/historical archives?

- **A**: Historical Google Earth imagery always lists exact street addresses.
- **B**: UTM projection reverses North/South hemisphere coordinates yearly.
- **C**: NDWI measures concrete age accurately.
- **D**: Shadow shifts, deciduous canopy changes, and construction timelines rule out false matches from transient shadows or lookalike roofs.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Shadow shifts, deciduous canopy changes, and construction timelines rule out false matches from transient shadows or lookalike roofs. [GEOINT-03].

    - **Why A is incorrect**: Incorrect: 'Historical Google Earth imagery always lists exact street addresses.' conflicts with GEOINT standards (GEOINT-03).
    - **Why B is incorrect**: Incorrect: 'UTM projection reverses North/South hemisphere coordinates yearly.' conflicts with GEOINT standards (GEOINT-03).
    - **Why C is incorrect**: Incorrect: 'NDWI measures concrete age accurately.' conflicts with GEOINT standards (GEOINT-03).

## 25. `SPEC-GEOINT-Q025` (SPEC-GEOINT | advanced)

[GEOINT Advanced Judgment #25] Resolving ambiguous evidence under `GEOINT-04`: why must spatial joins report boundary alignment and georeferencing positional uncertainty?

- **A**: Sub-pixel shifts between un-orthorectified layers or coarse raster resolution (`10m–30m`) can misassign border features.
- **B**: Shapefiles prohibit floating-point coordinates.
- **C**: Orthorectification strips EXIF cameras permanently.
- **D**: Geodesic Haversine assumes a cube planet model.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Sub-pixel shifts between un-orthorectified layers or coarse raster resolution (`10m–30m`) can misassign border features. [GEOINT-04].

    - **Why B is incorrect**: Incorrect: 'Shapefiles prohibit floating-point coordinates.' conflicts with GEOINT standards (GEOINT-04).
    - **Why C is incorrect**: Incorrect: 'Orthorectification strips EXIF cameras permanently.' conflicts with GEOINT standards (GEOINT-04).
    - **Why D is incorrect**: Incorrect: 'Geodesic Haversine assumes a cube planet model.' conflicts with GEOINT standards (GEOINT-04).

## 26. `SPEC-GEOINT-Q026` (SPEC-GEOINT | advanced)

[GEOINT Advanced Judgment #26] Resolving ambiguous evidence under `GEOINT-05`: which safety boundary restricts humanitarian and environmental GEOINT within OSINT-ATLAS?

- **A**: Banning NDVI calculation over agricultural floodplains.
- **B**: No military targeting, weapon guidance, live sensitive facility tracking, or exposure of vulnerable refugee/civilian locations.
- **C**: Forbidding QGIS offline package usage.
- **D**: Prohibiting public Copernicus Sentinel archives.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): No military targeting, weapon guidance, live sensitive facility tracking, or exposure of vulnerable refugee/civilian locations. [GEOINT-05].

    - **Why A is incorrect**: Incorrect: 'Banning NDVI calculation over agricultural floodplains.' conflicts with GEOINT standards (GEOINT-05).
    - **Why C is incorrect**: Incorrect: 'Forbidding QGIS offline package usage.' conflicts with GEOINT standards (GEOINT-05).
    - **Why D is incorrect**: Incorrect: 'Prohibiting public Copernicus Sentinel archives.' conflicts with GEOINT standards (GEOINT-05).

## 27. `SPEC-GEOINT-Q027` (SPEC-GEOINT | advanced)

[GEOINT Advanced Judgment #27] Resolving ambiguous evidence under `GEOINT-06`: what distinguishes NDWI (`(Green - NIR) / (Green + NIR)`) in flood and coastal impact workflows?

- **A**: Identifies subsurface fiber optic routes.
- **B**: Replaces coordinate transformations between DMS and Decimal Degrees.
- **C**: Highlights surface water extent changes cleanly before vs after severe storm events.
- **D**: Authenticates camera C2PA manifests automatically.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Highlights surface water extent changes cleanly before vs after severe storm events. [GEOINT-06].

    - **Why A is incorrect**: Incorrect: 'Identifies subsurface fiber optic routes.' conflicts with GEOINT standards (GEOINT-06).
    - **Why B is incorrect**: Incorrect: 'Replaces coordinate transformations between DMS and Decimal Degrees.' conflicts with GEOINT standards (GEOINT-06).
    - **Why D is incorrect**: Incorrect: 'Authenticates camera C2PA manifests automatically.' conflicts with GEOINT standards (GEOINT-06).

## 28. `SPEC-GEOINT-Q028` (SPEC-GEOINT | advanced)

[GEOINT Advanced Judgment #28] Resolving ambiguous evidence under `GEOINT-01`: how is UTM zone number calculated mathematically from longitude $\lambda \in [-180, 180)$?

- **A**: `lambda * 10` rounded to nearest odd prime.
- **B**: Absolute value of latitude divided by 15.
- **C**: Cosine similarity between equator and Greenwich.
- **D**: `floor((lambda + 180) / 6) + 1` (each longitudinal zone spanning 6 degrees).

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): `floor((lambda + 180) / 6) + 1` (each longitudinal zone spanning 6 degrees). [GEOINT-01].

    - **Why A is incorrect**: Incorrect: '`lambda * 10` rounded to nearest odd prime.' conflicts with GEOINT standards (GEOINT-01).
    - **Why B is incorrect**: Incorrect: 'Absolute value of latitude divided by 15.' conflicts with GEOINT standards (GEOINT-01).
    - **Why C is incorrect**: Incorrect: 'Cosine similarity between equator and Greenwich.' conflicts with GEOINT standards (GEOINT-01).

## 29. `SPEC-GEOINT-Q029` (SPEC-GEOINT | advanced)

[GEOINT Advanced Judgment #29] Resolving ambiguous evidence under `GEOINT-03`: why can cloud shadow mimic surface burn scars or standing water in automated spectral thresholds?

- **A**: Low optical reflectance in visible/NIR bands drops spectral indices ambiguously unless cloud-mask QA bands filter shadows first.
- **B**: Clouds emit active SAR X-band pulses.
- **C**: Burn scars always reflect maximum green wavelengths.
- **D**: Landsat QA bands invert UTM zone numbers.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Low optical reflectance in visible/NIR bands drops spectral indices ambiguously unless cloud-mask QA bands filter shadows first. [GEOINT-03].

    - **Why B is incorrect**: Incorrect: 'Clouds emit active SAR X-band pulses.' conflicts with GEOINT standards (GEOINT-03).
    - **Why C is incorrect**: Incorrect: 'Burn scars always reflect maximum green wavelengths.' conflicts with GEOINT standards (GEOINT-03).
    - **Why D is incorrect**: Incorrect: 'Landsat QA bands invert UTM zone numbers.' conflicts with GEOINT standards (GEOINT-03).

## 30. `SPEC-GEOINT-Q030` (SPEC-GEOINT | advanced)

[GEOINT Advanced Judgment #30] Resolving ambiguous evidence under `GEOINT-04`: why provide offline synthetic raster GeoJSON/CSV exercises alongside Copernicus Browser documentation?

- **A**: Copernicus Sentinel data charges per pixel download.
- **B**: Students on low-RAM offline systems or constrained networks can run deterministic spatial math identically without paid accounts.
- **C**: GeoPandas refuses local GeoJSON reading.
- **D**: WGS84 requires persistent remote GPU servers.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Students on low-RAM offline systems or constrained networks can run deterministic spatial math identically without paid accounts. [GEOINT-04].

    - **Why A is incorrect**: Incorrect: 'Copernicus Sentinel data charges per pixel download.' conflicts with GEOINT standards (GEOINT-04).
    - **Why C is incorrect**: Incorrect: 'GeoPandas refuses local GeoJSON reading.' conflicts with GEOINT standards (GEOINT-04).
    - **Why D is incorrect**: Incorrect: 'WGS84 requires persistent remote GPU servers.' conflicts with GEOINT standards (GEOINT-04).

