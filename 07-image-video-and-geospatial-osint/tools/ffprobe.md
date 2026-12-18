# Tool Guide: FFprobe

- **Official Documentation:** https://ffmpeg.org/ffprobe.html
- **License:** LGPLv2.1+ / GPLv2+ | **Last Verified:** `2026-12-17`
- **Host Status:** Verified installed (`/usr/bin/ffprobe`) | **Associated Labs:** `LAB-07-04` (`osint-video inspect`)

## 1. Purpose & Output Interpretation
Read-only stream/container inspector emitting structured JSON (`-print_format json`) covering `format` tags, stream codecs, `width`/`height`, `r_frame_rate` vs `avg_frame_rate`, audio `sample_rate`, and per-frame packet timing (`pts_time`, `pict_type`).

```bash
# Command Type: Local processing (verified /usr/bin/ffprobe)
ffprobe -v quiet -print_format json -show_format -show_streams clip.mp4
ffprobe -v quiet -select_streams v:0 -show_entries frame=pict_type,pts_time -of json clip.mp4
```

## 2. Limitations
- Container `creation_time` atoms are easily reset during re-muxing (`ffmpeg -c copy`) and default to camera internal clocks, never trusted external timestamps without corroboration (`07-07`).
