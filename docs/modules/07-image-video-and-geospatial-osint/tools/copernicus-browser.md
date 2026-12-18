# Tool Guide: Copernicus Browser (ESA / EU Earth Observation)

- **Official Documentation:** https://documentation.dataspace.copernicus.eu/Applications/Browser.html
- **Data Policy:** Copernicus Free, Full and Open Data Policy (proper EU Copernicus attribution) | **Last Verified:** `2026-12-17`
- **Associated Labs:** `LAB-07-07` (`osint-raster` models Sentinel-2 B4/B8 NDVI math cleanly offline)

## 1. Purpose & Free Capabilities
Browser-based and API portal accessing **Sentinel-2** (`10m` Optical + NIR), **Sentinel-1** (`C-band SAR` cloud-piercing radar), and atmospheric **Sentinel-5P** layers with custom band visualizers (`NDVI`, `NDWI`, False-Color `B8-B4-B3`), multi-date split-slider compare, and free registered downloads/OData quotas (`note free tier enforces fair-use processing unit caps`).

## 2. Analytical Limits
- `10m` Sentinel-2 GSD detects regional land-cover, reservoirs, road corridors, large warehouses, and deforestation—NOT small vehicles (`~2x4m`) or individual people (`07-15`).
- Free unauthenticated browsing lets you preview tiles; downloading full GeoTIFFs requires free Copernicus Data Space registration.
