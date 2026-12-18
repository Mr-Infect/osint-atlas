# Objectives — LAB-07-04

1. Inspect MP4 stream codecs (`h264`, `aac`), duration, creation tags, and `I/P/B` frame `pts_time` counts locally.
2. Extract only `I`-frames (`-skip_frame nokey -fps_mode vfr`) without duplicate frame padding.
3. Compute `SHA-256` & `pHash` across extracted keyframes and detect scene transition boundaries via perceptual Hamming jump!
