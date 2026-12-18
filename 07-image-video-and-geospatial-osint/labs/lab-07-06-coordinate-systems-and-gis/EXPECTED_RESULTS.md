# Expected Results — LAB-07-06

- DMS converts cleanly to `47.6205°, -122.3493°`, UTM `10N` (`EPSG:32610`).
- Haversine surface distance between `LM-01` and `LM-02`: `~1.73 km`.
- `civic_landmarks.geojson` passes RFC 7946 validation (`points_inside_first_polygon == ["Seattle Center Public Tower", "Civic Waterfront Pier"]`), while `swapped_lat_lon.geojson` fails cleanly.
