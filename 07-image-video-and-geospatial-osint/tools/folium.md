# Tool Guide: Folium

- **Official Documentation:** https://python-visualization.github.io/folium/
- **License:** MIT License | **Last Verified:** `2026-12-17`
- **Associated Labs:** `LAB-07-06` (zero-dep SVG GeoJSON exporter: `osint-geojson --svg`)

## 1. Purpose & OPSEC Watchouts
Generates interactive Leaflet web maps (`map.save("pins.html")`) directly from Python GeoJSON/coordinate lists.
- **OPSEC & Offline Note**: Live tile layers (`OpenStreetMap`, `CartoDB`) load map PNG tiles from third-party tile servers whenever the HTML file opens in a browser, exposing your investigator IP unless using a cached local tile server or offline SVG preview (`osint-geojson --svg`).
