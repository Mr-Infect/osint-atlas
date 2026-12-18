# Lesson 07-12: Geospatial Intelligence Fundamentals

**Lesson ID:** `07-12` | **Estimated Duration:** 75 minutes | **Prerequisites:** `07-01`, `07-05`

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Convert geographic coordinates cleanly between **Degrees-Minutes-Seconds (DMS)**, **Degrees-Decimal Minutes (DDM)**, and **Decimal Degrees (DD)**.
2. Interpret signed hemisphere conventions (`+N / -S`, `+E / -W`) and avoid classic lat/lon transposition mistakes.
3. Quantify precision bounds of decimal degree truncation (why `5` vs `2` decimals differ by ~1.1 km vs ~1.1 m!).
4. Frame geospatial verification strictly around civilian environmental, infrastructure, and public landmark problems (`ETHICS.md`).

---

## 1. Latitude & Longitude Angular Coordinates
- **Latitude ($\phi$)**: Angle North (`+`) or South (`-`) of the Equator $\in [-90^\circ, +90^\circ]$. Parallels shrink toward poles ($1^\circ \text{ lat} \approx 111.1\text{ km}$ everywhere roughly, slightly larger near poles due to oblateness).
- **Longitude ($\lambda$)**: Angle East (`+`) or West (`-`) of the Prime Meridian (Greenwich) $\in [-180^\circ, +180^\circ]$. Meridians converge at the poles:
  $$1^\circ \text{ lon} \approx 111.32 \cdot \cos(\phi)\text{ km}$$
  At the Equator (`0°`), $1^\circ$ longitude $\approx 111\text{ km}$; at `60°N`, $1^\circ$ longitude $\approx 55.7\text{ km}$!

---

## 2. Converting DMS $\leftrightarrow$ Decimal Degrees (Worked Example)
**Convert `47° 36' 22.32" N, 122° 19' 55.56" W` into Decimal Degrees:**
$$\text{DD} = \text{sign} \times \left(D + \frac{M}{60} + \frac{S}{3600}\right)$$
- Latitude (`N` -> `+`): $47 + \frac{36}{60} + \frac{22.32}{3600} = 47 + 0.6 + 0.0062 = \mathbf{+47.6062^\circ}$
- Longitude (`W` -> `-`): $-\left(122 + \frac{19}{60} + \frac{55.56}{3600}\right) = -(122 + 0.316667 + 0.015433) = \mathbf{-122.3321^\circ}$

*Common Trap*: EXIF `GPSLatitude` stores unsigned DMS tuples alongside a separate `GPSLatitudeRef` (`N`/`S`) and `GPSLongitudeRef` (`E`/`W`). Ignoring `W` drops a North American site into East Asia (`+122°` vs `-122°`)!

---

## 3. Coordinate Precision & Honest Uncertainty
| Decimal Places | Equatorial Resolution ($\approx$) | Appropriate OSINT Claim Granularity |
|---|---|---|
| `1` (`47.6°`) | `~11.1 km` | Metropolitan district / city scale |
| `2` (`47.61°`) | `~1.11 km` | Neighborhood / park sector |
| `3` (`47.606°`) | `~111 m` | City block / intersection |
| `4` (`47.6062°`) | `~11.1 m` | Public plaza / building facade |
| `5` (`47.60621°`) | `~1.1 m` | Specific bridge span / doorway (only claim if visual geometry pins to meters!) |

Never publish `8` fake decimal places (`~1 mm`!) copied from a map click when visually you only narrowed a photograph to a 50-meter bridge span! Match reported precision and uncertainty radii explicitly (`47.6062°, -122.3321° ± 25m`).

---

## 4. Knowledge Check
1. **What happens if an extraction script forgets to apply `-1` for `GPSLongitudeRef = 'W'` on Chicago (`87.6298° W`)?**
   - *Answer*: It places the pin at `+87.6298° E` in Western China/Central Asia instead of North America.
2. **At `45° N`, roughly how many kilometers span `1°` of longitude compared to `1°` of latitude?**
   - *Answer*: Latitude stays `~111 km`, whereas longitude shrinks by $\cos(45^\circ) \approx 0.7071$ to `~78.7 km`.

---

## 5. Key Takeaways & References
- Check `N/S` and `E/W` sign conventions on every DMS conversion.
- Report honest uncertainty circles rather than false sub-millimeter decimal digits.

**References:**
- `M07-REF-10`: PROJ Geodetic Coordinate Concepts (https://github.com/pyproj4/pyproj)

**Next Recommended Lesson:** [07-13: Coordinate Systems and Map Projections](07-13-coordinate-systems-and-map-projections.md)
