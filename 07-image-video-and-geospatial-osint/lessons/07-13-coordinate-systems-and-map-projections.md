# Lesson 07-13: Coordinate Systems and Map Projections

**Lesson ID:** `07-13` | **Estimated Duration:** 90 minutes | **Prerequisites:** `07-12`

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Distinguish **geodetic datums** (`WGS84`), **geographic CRSs** (`EPSG:4326`), and **projected planar CRSs** (`EPSG:3857` Web Mercator, **UTM**, **MGRS**).
2. Explain projection tradeoffs (**conformal** shape-preserving vs **equal-area**) and why computing distances or polygon areas in `EPSG:3857` produces large high-latitude errors.
3. Determine a point's **UTM Zone** manually from longitude (`floor((lon + 180) / 6) + 1`) and interpret Easting/Northing meters cleanly.
4. Compute **Haversine** great-circle surface distances mathematically and verify results in `osint-coord`.

---

## 1. Datums, EPSG Identifiers & Why 100-Meter Shifts Happen
A flat `(x, y)` map coordinate is meaningless without its **Coordinate Reference System (CRS)**:
- **Datum**: Ellipsoid fit modeling Earth's shape. Modern GPS uses **WGS84 (`EPSG:4326`)**. Legacy regional topographic sheets (`NAD27`, `Tokyo`, `Pulkovo 1942`) shift identical coordinates by **50–300+ meters** if mislabeled as WGS84!
- **`EPSG:4326` (WGS84 Geographic)**: Angular degrees `(lon, lat)`. Good for storage and geodesic math; **never** run Euclidean $\sqrt{\Delta x^2 + \Delta y^2}$ in degrees!
- **`EPSG:3857` (Web Mercator)**: Spherical projection powering Leaflet/OSM/Google web tiles. Preserves local angles (**conformal**) so city intersections stay `90°`, **but inflates area and scale by $\sec^2(\phi)$**: at `60°N` (Oslo/Helsinki), objects render **4x larger area** (`2x` linear scale!) than at the Equator (`Africa` is actually `14x` larger than Greenland, yet Mercator draws them similar in size!).

---

## 2. UTM and MGRS Metric Grids
**Universal Transverse Mercator (`UTM`)** slices Earth from `80°S` to `84°N` into **60 vertical zones**, each $6^\circ$ wide (`EPSG:32601`..`32660` North, `32701`..`32760` South):
- **Zone Formula**: $\text{Zone} = \lfloor (\lambda + 180) / 6 \rfloor + 1$.
  Example for Greenwich ($\lambda = 0^\circ$): $\lfloor 180 / 6 \rfloor + 1 = \mathbf{31}$ (`31N`!).
  Example for Seattle ($\lambda = -122.3321^\circ$): $\lfloor 57.6679 / 6 \rfloor + 1 = 9 + 1 = \mathbf{10}$ (`10N`, `EPSG:32610`!).
- **Easting**: Zone central meridian is assigned `500,000 m` false easting so eastings remain positive (`~166k–834k m`).
- **Northing**: Equator = `0 m` in Northern Hemisphere (`10,000,000 m` false northing in Southern Hemisphere).
- **MGRS (Military Grid Reference System)**: Compact alphanumeric grid overlay atop UTM (`10T ET 50187 72915`), replacing leading 100 km easting/northing digits with two-letter grid square codes—common in humanitarian/emergency dispatch logs (`note truncation = area box, not pinpoint!`).

---

## 3. Great-Circle Distance: Haversine Worked Example
Between Point A (`47.6062°, -122.3321°` Seattle) and Point B (`45.5152°, -122.6784°` Portland):
1. Convert to radians: $\Delta\phi = -0.036495\text{ rad}$, $\Delta\lambda = -0.006044\text{ rad}$.
2. Apply Haversine ($R = 6371.0088\text{ km}$):
   $$a = \sin^2(\Delta\phi / 2) + \cos\phi_1\cos\phi_2\sin^2(\Delta\lambda / 2) \approx 0.0003373$$
   $$d = 2R\operatorname{atan2}(\sqrt{a}, \sqrt{1 - a}) \approx \mathbf{233.9\text{ km}}$$

```bash
# Command Type: Local processing (verified via osint-coord in LAB-07-06)
.venv/bin/python -c '
import math
def haversine_km(lat1, lon1, lat2, lon2):
    r = 6371.0088
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = math.radians(lat2 - lat1), math.radians(lon2 - lon1)
    a = math.sin(dp/2)**2 + math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
    return 2 * r * math.atan2(math.sqrt(a), math.sqrt(1 - a))
print("Seattle->Portland km:", round(haversine_km(47.6062, -122.3321, 45.5152, -122.6784), 2))
'
```

*(Note: Spherical Haversine matches WGS84 ellipsoidal Vincenty/Karney within `~0.3%` globally—far better than broken `EPSG:3857` planar buffers, which overshoot by `+49%` at `48°N`!)*

---

## 4. Knowledge Check
1. **An analyst draws a 10 km radius buffer using planar Euclidean coordinates in `EPSG:3857` around Reykjavik (`64.1° N`). How does true physical ground distance compare?**
   - *Answer*: Because Web Mercator stretches linear scale by $\sec(64.1^\circ) \approx 2.29$, a nominal `10 km` `EPSG:3857` circle spans only **`~4.37 km`** on the real Earth! Always use UTM or geodesic buffers instead.
2. **Which UTM Zone contains `-73.9857° W`?**
   - *Answer*: $\lfloor (-73.9857 + 180) / 6 \rfloor + 1 = \lfloor 106.0143 / 6 \rfloor + 1 = 17 + 1 = \mathbf{18}$ (`18N`).

---

## 5. Key Takeaways & References
- Reserve `EPSG:3857` strictly for tile visualization; run metric area/buffer math in local **UTM** and global distances via **Haversine / geodesic** solvers.

**References:**
- `M07-REF-10`: PyProj CRS & Projections Docs (https://github.com/pyproj4/pyproj)

**Next Recommended Lesson:** [07-14: GIS and Spatial Data Analysis](07-14-gis-and-spatial-data-analysis.md)
