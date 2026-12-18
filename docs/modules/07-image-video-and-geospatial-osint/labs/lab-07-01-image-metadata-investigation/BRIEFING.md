# Briefing — LAB-07-01

You received three synthetic inspection images inside `lab-work/lab-07-01/`:
1. `landmark_unedited.png`: Synthetic capture carrying consistent `DateTimeOriginal` and `GPSDateStamp` (`2026:10:12`) plus `GPSLongitudeRef = W`.
2. `contradictory_export.jpg`: A JPEG claiming `"straight from camera"`, yet carrying `ModifyDate < DateTimeOriginal`, mismatched `GPSDateStamp`, an embedded `IFD1` thumbnail pointer, and `Software: GIMP 2.10`.
3. `spoofed_ext.jpg`: A raw PNG bitmap renamed intentionally to `.jpg` to test format detection!
