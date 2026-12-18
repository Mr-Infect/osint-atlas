# SOP: Video Evidence Acquisition & Timeline Analysis

1. **Capture Original Container Stream Safely**: Preserve downloaded container + HTTP source URL + UTC capture timestamp + `SHA-256` manifest.
2. **Inspect Container & Codecs (`ffprobe`)**: Dump format atoms (`creation_time`, `encoder`), stream codecs (`H.264`, `AAC`), and compare `r_frame_rate` vs `avg_frame_rate` (`VFR` detection).
3. **Extract Frames With Exact `PTS` Timing (`osint-video` / `FFmpeg`)**: Use `-skip_frame nokey` or scene-change `gt(scene,0.35)` with `-vsync vfr` to prevent artificial duplicate padding.
4. **Audit Audio-Visual Continuity**: Plot audio waveform/spectrogram alongside cut points to spot spliced silence or mismatched acoustic background floors; index extracted keyframes via `osint-phash`.
