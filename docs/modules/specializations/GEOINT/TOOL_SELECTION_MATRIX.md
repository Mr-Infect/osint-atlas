# GEOINT Tool Selection Framework

See centralized catalog at [../TOOL_CATALOG.md](../TOOL_CATALOG.md).

| Ecosystem Tool | Purpose | License / Tier | Offline Alternative Inside `.venv` |
|---|---|---|---|
| QGIS / GDAL / Rasterio | Open GIS & Raster Analysis | GPL / MIT / BSD | `workspaces.geoint_transform_and_ndvi` |
| GeoPandas / Shapely / PyProj | Vector Joins & CRS Transforms | BSD / MIT | Pure-Python Haversine & UTM math |
| Copernicus / USGS EarthExplorer | Public Sentinel & Landsat Imagery | Open / Free Reg | Pre-bundled offline multispectral sample arrays |
| OpenStreetMap / Folium | Open Vector Basemaps & Overlays | ODbL / MIT | Static local GeoJSON overlays |
