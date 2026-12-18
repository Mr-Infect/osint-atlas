# Tool Guide: GDAL / OGR (`gdalinfo`, `gdalwarp`, `ogr2ogr`)

- **Official Documentation:** https://gdal.org/
- **License:** MIT / X11-style Open-Source License | **Last Verified:** `2026-12-17`
- **Associated Labs:** `LAB-07-06`, `LAB-07-07` (lightweight pure-Python PPM/CSV raster alternative: `osint-raster`)

## 1. Purpose & Essential CLI Commands
Foundational C++ geospatial translator underneath QGIS, Rasterio, GeoPandas, and PostGIS (`GDAL` handles rasters; `OGR` handles vectors).

```bash
# Command Type: Local processing (optional OSGeo CLI install)
gdalinfo sentinel_crop.tif
gdalwarp -t_srs EPSG:32610 -r bilinear input_wgs84.tif output_utm10n.tif
ogr2ogr -f GeoJSON -t_srs EPSG:4326 output.geojson input_utm.gpkg
```

## 2. Pitfalls & Limitations
- Never run `-r bilinear` on discrete **classification labels** (e.g., land-cover class integers `1, 2, 3`)—averaging class `1` and `3` creates fake class `2`! Use `-r near` (nearest-neighbor) for categorical rasters and `-r bilinear` only for continuous reflectance/elevation values.
