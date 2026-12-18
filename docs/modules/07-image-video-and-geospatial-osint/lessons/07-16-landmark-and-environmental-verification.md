# Lesson 07-16: Landmark and Environmental Verification

**Lesson ID:** `07-16` | **Estimated Duration:** 75 minutes | **Prerequisites:** `07-12`–`07-15`

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Execute systematic **funnel-down visual geolocation** (`Country/Region -> City/Transit -> Exact Vantage Point`) using observable public environmental clues.
2. Interpret **public signage, driving side, road paint, architectural style, utility infrastructure, terrain elevation, and vegetation biomes** cleanly.
3. Cross-verify hypothesized sightlines against **OpenStreetMap (`OSM`)**, historical satellite layers, and terrain line-of-sight geometry.
4. Uphold strict ethical limits preventing private residential pinpointing or sensitive live tracking.

---

## 1. Visual Geolocation Funnel Methodology
Never guess a single iconic building instantly (`Confirmation Bias`); step methodically from macro context to micro sightlines:

```
  [Macro Clues: Language/Script, Left/Right Traffic, Sun Hemisphere, Biome]
                         |
  [Regional Clues: Transit Livery, Highway Shields, Architecture, Mountain Skyline]
                         |
  [Micro Corroboration: Crosswalk Stripe Geometry, Corner Rooflines, Pole Spacing via OSM/Satellite]
```

### High-Value Public Environmental Signals
1. **Language & Bilingual Signage**: Exact script + regional vocabulary (`"Parking"` vs `"Car Park"`, Cyrillic vs Latin diacritics `ć`/`š`, street suffix formatting). Be careful translating blurry text blindly (`07-09` & `03-09`)!
2. **Transport & Road Geometry**: Left- vs right-hand traffic orientation, yellow centerlines vs all-white dashed lanes, pedestrian crossing designs, public bus liveries, and railway overhead catenary style.
3. **Architecture & Micro-Topography**: Brick patterns, roof gable geometry, bridge truss spans (`Warren` vs `suspension`), hillside slopes visible behind rooftops.
4. **Cross-Checking Line of Sight (`Ground Photo <-> Overhead Satellite`)**: A valid geolocation must match **every fixed foreground-to-background ray**: if Tower T stands directly left of Bridge B in a street photo, your candidate camera pin on OpenStreetMap/Google Earth **must** place Tower T left of Bridge B along that exact azimuth!

---

## 2. Guardrails & Ethical Restraints
- Always state match confidence honestly (`High`: 3+ independent intersecting structural sightlines confirmed against OSM/historical imagery; `Moderate`: city/corridor match with partial sightlines; `Low`: generic biome/climate clues only).
- **Zero Private Residence Exercises**: Focus strictly on public squares, bridges, transport hubs, ports, and environmental landmarks (`ETHICS.md`).

---

## 3. Knowledge Check
1. **Two candidate bridge locations along a river share similar green steel trusses. How do you distinguish which bridge appears in a ground photograph?**
   - *Answer*: Check **sightline parallax** and **background alignment** against overhead satellite/OSM layers—compare river bank curvature, adjacent building roof angles, lane count, and pylon spacing!
2. **Why can a store chain sign (`"Starbucks"` or `"Spar"`) never narrow a country alone?**
   - *Answer*: Multinational franchise branding spans dozens of countries; pair shop signs with secondary national cues (script/language, phone prefix format on shopboards, electrical socket/bollard design, transit plates).

---

## 4. Key Takeaways & References
- Work macro-to-micro and verify strict angular **sightline alignment** on overhead GIS layers before calling a match.

**References:**
- `M07-REF-16`: Bellingcat Visual Geolocation Guides (https://www.bellingcat.com/resources/)

**Next Recommended Lesson:** [07-17: Chronolocation and Temporal Verification](07-17-chronolocation-and-temporal-verification.md)
