# Lesson 07-08: Video Frame Extraction and Timeline Analysis

**Lesson ID:** `07-08` | **Estimated Duration:** 75 minutes | **Prerequisites:** `07-07`, `07-04`

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Extract raw frames cleanly using **keyframe (`I`-frame) selection**, **uniform fixed-interval sampling**, and **automated scene-change detection** in `FFmpeg`.
2. Reconstruct exact millisecond-accurate timelines from **`ffprobe` `PTS` packet frames** and correlate visual cuts with audio discontinuities.
3. Identify video splice/editing indicators (hard GoP resets, non-uniform quality transitions, dropped/duplicated frame cadences, subtitle desync).
4. Feed extracted keyframes into `osint-phash` (`07-04`) to cross-index video appearances against static image archives!

---

## 1. Frame Extraction Strategies Compared

| Strategy | FFmpeg Pattern | Best Investigation Purpose | Resource Cost (`4–8 GB` Laptop) |
|---|---|---|---|
| **Uniform Rate (`-vf fps=1`)** | `ffmpeg -i clip.mp4 -vf fps=1 out_%04d.png` | Reconstructing continuous chronological second-by-second motion | Moderate (`60` PNGs per minute) |
| **Scene-Change Detection** | `ffmpeg -i clip.mp4 -vf "select='gt(scene,0.35)',showinfo" -vsync vfr scene_%04d.png` | Surfacing camera cuts, slide switches, or spliced inserts fast | Low–Moderate (skips static frames) |
| **Keyframes Only (`I`-frames)** | `ffmpeg -skip_frame nokey -i clip.mp4 -vsync vfr key_%04d.png` | Rapid reverse-search candidate extraction at zero motion-prediction blur | Lowest (`fast linear keyframe seek`) |

---

## 2. Inspecting Exact Frame Timing & Potential Edits
```bash
# Command Type: Local processing (verified available binary: /usr/bin/ffprobe)
# Dump frame-by-frame pict_type (I/P/B) and exact presentation timestamp pkt_pts_time:
ffprobe -v quiet -select_streams v:0 \
  -show_entries frame=pict_type,pts_time \
  -of csv=p=0 clip.mp4 | head -n 15
```

### What Splice & Re-Encoding Clues Look Like (`LAB-07-04`)
1. **Irregular Scene Jump + Audio Click / Gap**: In continuous physical recording, environmental background acoustics (`wind`, `traffic hum`) flow uninterrupted; a hard edit jumps visual motion instantly while breaking ambient noise phase.
2. **Duplicate / Frozen Frame Padding**: Re-timing 24 fps cinema or screen-recording gaps inserts identical consecutive frames (`frame[k] == frame[k+1]`) measurable cleanly via zero `dHash` distance across adjacent uniform frames!
3. **Cross-Modal Indexing**: Hashing keyframes with `osint-phash` discovers when a "live video stream" merely pans/zooms across an older recycled viral photograph (`07-05`)!

---

## 3. Knowledge Check
1. **Why does `-vsync vfr` matter when extracting `select='gt(scene,0.35)'` or `-skip_frame nokey` frames in FFmpeg?**
   - *Answer*: Without `-vsync vfr` (`-fps_mode vfr`), FFmpeg duplicates frames to maintain constant output FPS, emitting redundant copies across gaps.
2. **How can perceptual hashing (`dHash`) speed up manual review of a 10-minute static street-camera clip?**
   - *Answer*: Deduplicating consecutive frames with Hamming distance `<= 2` discards thousands of identical static background frames, leaving only genuine scene transitions or moving objects!

---

## 4. Key Takeaways & References
- Combine `I`-frame / scene-change extraction with `ffprobe` `pts_time` logging before asserting timing gaps.
- Always pair visual cut checks with audio-waveform continuity.

**References:**
- `M07-REF-04`: FFmpeg Video Filters (`select`, `showinfo`, `vsync`)

**Next Recommended Lesson:** [07-09: OCR and Document Image Analysis](07-09-ocr-and-document-image-analysis.md)
