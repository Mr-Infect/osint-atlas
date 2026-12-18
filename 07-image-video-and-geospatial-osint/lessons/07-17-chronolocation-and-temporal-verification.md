# Lesson 07-17: Chronolocation and Temporal Verification

**Lesson ID:** `07-17` | **Estimated Duration:** 80 minutes | **Prerequisites:** `07-15`, `07-16`

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Define **chronolocation** cleanly as narrowing capture date and/or local solar time using physical, environmental, and infrastructural timeline anchors.
2. Compute **solar elevation ($\theta_e$)** from upright object height $H$ and flat ground shadow length $L$ ($\tan\theta_e = H / L$) and estimate shadow **azimuth direction** relative to compass bearings (`North`/`South`).
3. Cross-check **infrastructural construction markers** (`not before` lower bound), **destruction/removal markers** (`not after` upper bound), **weather archives**, and **seasonal vegetation states**.
4. Articulate chronolocation **uncertainty bounds** (e.g., `"two symmetric seasonal windows unless weather/leaf state breaks symmetry"`!).

---

## 1. Bounding Capture Windows (`Not Before` vs. `Not After`)
A photograph rarely pins time to a single clock minute alone—instead, analysts construct bracketed **temporal intervals**:
- **`Not Before` ($t_{\min}$)**: Presence of a newly painted mural, newly opened transit station canopy, new smartphone billboard advertisement, or satellite-confirmed construction completion.
- **`Not After` ($t_{\max}$)**: Earliest known web publication timestamp (`07-05`), later verified demolition of a building visible in the background, or snow-free winter clearing later paved over.

---

## 2. Shadow Geometry & Solar Position Math (Worked Example)
Once a scene is reliably geolocated (`lat, lon`), overhead daylight shadows act as a **physical sundial**:
1. **Shadow Azimuth (`Compass Angle`)**: Measure the ground vector from an upright lamp post's base to the tip of its shadow relative to True North (using known street grid bearing on `OSM`!). The sun sits strictly **$180^\circ$ opposite** that shadow direction!
   - *Hemisphere / Time Sanity Check*: In mid-northern latitudes (`Seattle`, `London`), solar noon sun lies roughly **South**, casting shadows **North**! Seeing a shadow stretch North-West implies morning (`sun SE`), whereas stretching North-East implies afternoon (`sun SW`).
2. **Solar Elevation ($\theta_e$) from Ratio $H / L$**:
   If a vertical bollard known via civic spec to stand $H = 1.20\text{ m}$ tall casts a flat level ground shadow $L = 1.60\text{ m}$ long:
   $$\theta_e = \operatorname{atan}\left(\frac{H}{L}\right) = \operatorname{atan}(0.75) \approx \mathbf{36.87^\circ}$$

### Critical Chronolocation Ambiguities (Avoid Overclaiming!)
- **Slope Distortion**: Measuring shadow length uphill or downhill violates flat-plane trigonometry (`tan = H / L`), skewing calculated sun altitude dramatically! Verify terrain flatness on a DEM/street map first.
- **Two Equal Dates Per Year**: Sun altitude matches symmetrically on *two* dates equidistant from solstices (e.g., April vs August)—so solar elevation alone leaves two possible seasons until **leaf foliage, snow, event banners, or weather logs** break the symmetry!
- **Lens Distortion & Oblique Perspective**: Measuring `H` and `L` purely in skewed pixel counts without perspective rectification introduces large error margins—state honest time ranges (`e.g., ~10:15–11:15 local solar time`) rather than fake pinpoint precision (`10:43:12`)!

---

## 3. Knowledge Check
1. **A photo at `48° N` (Northern Hemisphere) shows long shadows stretching due East (`90°`) with sun altitude `22°`. Roughly what part of day is it?**
   - *Answer*: Shadows pointing East mean the sun sits West at low altitude (`22°`)—clearly **late afternoon / pre-sunset**!
2. **A shadow angle calculation gives solar elevation `50°` at solar noon for a Seattle plaza (`47.6° N`), matching BOTH late April and mid-August. What non-solar clues distinguish spring from late summer?**
   - *Answer*: Deciduous foliage flowering vs dry grass/summer heat haze, historical local weather telemetry (rain/cloud records), street banners, or satellite construction states (`not before / not after`).

---

## 4. Key Takeaways & References
- Combine `Not Before / Not After` infrastructure anchors, solar azimuth/elevation physics, and archival meteorological checks cleanly.
- Account for sloped ground, perspective distortion, and seasonal solstice symmetry in uncertainty reporting.

**References:**
- `M07-REF-16`: Bellingcat Shadow & Chronolocation Guides (https://www.bellingcat.com/resources/)

**Next Recommended Lesson:** [07-18: Professional Multimedia Investigation Workflow](07-18-professional-multimedia-investigation-workflow.md)
