# Expected Results — LAB-07-01

- `landmark_unedited.png`: `detected_format="PNG"`, `GPSLatitudeDD=47.6062`, `GPSLongitudeDD=-122.3321`, 0 chronological errors.
- `contradictory_export.jpg`: flags `ModifyDate < DateTime`, `GPSDateStamp` mismatch, `Software: GIMP 2.10`, and `has_ifd1_thumbnail=true`.
- `spoofed_ext.jpg`: flags `extension_matches=false` (`PNG` inside `.jpg`).
