# Hints — LAB-07-01

- Inspect `exif_tags.GPSLongitudeDD`: `-122.3321` must carry a negative sign due to `GPSLongitudeRef == 'W'`.
- Notice `contradictory_export.jpg` includes an XMP packet (`http://ns.adobe.com/xap/1.0/`) exposing `CreatorTool`.
