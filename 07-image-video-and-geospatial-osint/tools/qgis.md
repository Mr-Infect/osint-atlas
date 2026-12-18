# Tool Guide: QGIS

- **Official Documentation:** https://docs.qgis.org/
- **License:** GNU GPLv2+ | **Last Verified:** `2026-12-17`
- **Associated Labs:** `LAB-07-06`, `LAB-07-07` (`osint-coord`, `osint-geojson`, `osint-raster` provide headless lightweight CLI parity)

## 1. Purpose & Key Capabilities
Full open-source desktop GIS supporting **GeoPackage**, **GeoJSON**, **GeoTIFF**, **OSM/XYZ basemaps**, on-the-fly **CRS reprojection**, **Raster Calculator** (`(B8 - B4)/(B8 + B4)` for NDVI!), sightline measurement, and print-grade map composition.

## 2. Resource & Accuracy Tips (`4–8 GB RAM`)
- Beware **"On-the-Fly" CRS Illusion**: QGIS projects layers into `Project CRS` visually (`default often EPSG:4326 or 3857`), which can fool users into running Euclidean tools on distorted Web Mercator layers! Always save/reproject layers explicitly to the matching local **UTM zone (`EPSG:326xx`)** before running area/buffer measurements (`07-13`).
- Use `QuickMapServices` / `XYZ Tiles` carefully knowing external basemap tile requests contact remote servers (`OPSEC` note!).
