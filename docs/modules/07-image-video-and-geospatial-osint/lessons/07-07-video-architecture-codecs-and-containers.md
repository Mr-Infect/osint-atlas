# Lesson 07-07: Video Architecture, Codecs, and Containers

**Lesson ID:** `07-07` | **Estimated Duration:** 85 minutes | **Prerequisites:** `07-02`, `07-03`

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Separate **multimedia containers** (`MP4`/`ISOBMFF`, `MKV`/`Matroska`, `WebM`) from elementary **codecs** (`H.264/AVC`, `H.265/HEVC`, `VP9/AV1`, `AAC`, `Opus`).
2. Explain inter-frame temporal compression: **Group of Pictures (`GoP`)**, standalone **`I`-frames**, forward-predicted **`P`-frames**, and bidirectional **`B`-frames**.
3. Distinguish **Presentation Timestamp (`PTS`)** from **Decode Timestamp (`DTS`)** and explain why smartphones use **Variable Frame Rate (`VFR`)**.
4. Inspect stream layout, codec tags, creation atoms, and bitrate anomalies locally via `ffprobe`.

---

## 1. Containers vs. Codecs
Confusing `.mp4` with `"H.264"` causes endless analytical errors:
- **Container**: Wrapper format organizing streams, timebases, chapters, subtitles, and metadata (`MP4` uses ISOBMFF boxes like `ftyp`, `moov`, `mdat`, `udta`; `MKV` uses binary `EBML` tags allowing near-arbitrary codecs; `WebM` is an MKV subset restricting video to `VP8/VP9/AV1` and audio to `Vorbis/Opus`).
- **Codec**: Mathematical compression algorithm shrinking pixels (`H.264/AVC`, `H.265/HEVC` higher efficiency with stricter patent licensing, `AV1` royalty-free) or audio (`AAC`, `Opus`, uncompressed `PCM`).

---

## 2. Temporal Compression: I, P, B Frames & PTS vs. DTS
Because consecutive video frames look ~95% identical, codecs achieve massive savings by coding *differences* across a **Group of Pictures (`GoP`)**:
- **`I`-frame (Intra-coded Keyframe)**: Complete standalone JPEG-like picture containing zero references to other frames. Seek points start cleanly on `I`-frames (`IDR`).
- **`P`-frame (Predicted)**: Encodes motion vectors + residual deltas relative to *earlier* `I`/`P` frames.
- **`B`-frame (Bi-predicted)**: References *both* past and future `I`/`P` anchors! Because a decoder must decode future `P_3` *before* reconstructing intermediate `B_1` and `B_2`:
  - **Decode Timestamp (`DTS`)** orders bitstream ingestion (`I_0, P_3, B_1, B_2...`).
  - **Presentation Timestamp (`PTS`)** orders wall-clock playback (`I_0, B_1, B_2, P_3...`).

### Variable Frame Rate (`VFR`) Watchout
Mobile phones drop frame rates dynamically (`30 fps -> 18 fps`) in low light to preserve shutter exposure. Simply multiplying frame index `frame_num / 30.0` drifts off true elapsed seconds! Always extract `pkt_pts_time` directly from `ffprobe`.

---

## 3. Practical Inspection via `ffprobe` (`Local processing`)
```bash
# Command Type: Local processing (verified available binary: /usr/bin/ffprobe)
# Inspect container format tags, stream codecs, resolution, bitrates, and VFR timing:
ffprobe -v quiet -print_format json -show_format -show_streams sample.mp4
```

- **What `-show_format -show_streams` reveals**:
  - `format.tags.encoder`: e.g., `Lavf60.x` (`FFmpeg` re-encoded!) vs mobile OS firmware signature (`com.apple.quicktime.make`).
  - `streams[0].r_frame_rate` vs `avg_frame_rate`: Divergence signals Variable Frame Rate!
  - `creation_time`: UTC container timestamp (`moov` metadata atom—also trivially rewritten by re-muxers like `ffmpeg -c copy -metadata creation_time=...`!).

---

## 4. Knowledge Check
1. **Why can `DTS` and `PTS` differ inside an H.264 `.mp4` stream containing `B`-frames?**
   - *Answer*: Because `B`-frames depend bidirectionally on future reference `P`/`I` frames, the decoder must ingest future anchors earlier (`DTS < future PTS`) before rendering frames in display order (`PTS`).
2. **You spot `encoder: Lavf58.76.100` in a raw witness clip claimed to be an unedited direct phone camera file. What does that indicate?**
   - *Answer*: It was written or re-muxed by `libavformat` (`FFmpeg`/social transcoder), not saved untouched directly by the native smartphone camera pipeline (`07-08` checks whether re-encoding came from messaging compression vs editing).

---

## 5. Key Takeaways & References
- Separate containers (`MP4`/`MKV`/`WebM`) from elementary stream codecs (`H.264`, `HEVC`, `Opus`).
- Always rely on `pkt_pts_time` rather than fixed nominal FPS when reconstructing clip timelines.

**References:**
- `M07-REF-04`: FFmpeg & FFprobe Stream Inspection Docs (https://ffmpeg.org/documentation.html)

**Next Recommended Lesson:** [07-08: Video Frame Extraction and Timeline Analysis](07-08-video-frame-extraction-and-timeline-analysis.md)
