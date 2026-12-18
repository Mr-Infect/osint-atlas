# Briefing — LAB-07-06

Process `civic_landmarks.geojson` alongside a deliberately corrupted `swapped_lat_lon.geojson` fixture. Validate coordinate transforms (`47° 37' 13.80" N, 122° 20' 57.48" W` -> `UTM 10N EPSG:32610`), quantify Web Mercator vs Haversine error bounds, confirm both public landmarks lie inside `Cedar Basin Monitoring Zone`, and export vector SVG visualization cleanly offline.
