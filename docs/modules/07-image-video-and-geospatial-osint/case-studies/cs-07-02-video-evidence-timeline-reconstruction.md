# Case Study 07-02: Video Evidence Timeline Reconstruction

**Case ID:** `CS-07-02` | **Status:** Synthetic Educational Scenario | **Related Labs:** `07-07`, `07-08`, `LAB-07-04`

---

## 1. Background & Intelligence Requirements
An unverified 3-second clip (`synthetic_event.mp4`) circulated as `"continuous single-take eyewitness footage"` of a facility perimeter inspection.
- **PIR-01**: Determine stream container integrity, verify whether the footage is one continuous capture or multi-scene edited/spliced sequence, and preserve keyframe anchors.

## 2. Investigation Scope, Evidence & Methodology
- Read-only stream probe (`osint-video inspect` / `ffprobe`), packet `pts_time` & `pict_type` timeline audit, keyframe VFR extraction (`osint-video keyframes`), perceptual Hamming scene-delta comparison, and audio spectrogram inspection.

## 3. Technical Reasoning & Alternative Explanations
- **Metadata vs Real Cut**: Container metadata carries `creation_time = 2026-11-10T12:00:00Z` and `Lavf` muxer signatures (consistent with transcoding rather than native hardware capture).
- **Keyframe & Audio Discontinuity**: Packet inspection confirms hard `I`-frame transition cleanly at **`t = 1.500s`**, coinciding simultaneously with a perceptual `pHash` frame structural discontinuity AND an abrupt pitch discontinuity (`440 Hz -> 880 Hz`) in the AAC audio track (`07-08`, `07-10`).
- **Alternative Hypothesis**: Could Variable Frame Rate (`VFR`) camera lag mimic a splice? VFR varies temporal frame spacing (`pts_time`), NOT instantaneous pixel scene + ambient audio frequency discontinuities simultaneously!

## 4. Findings, Confidence & Lessons Learned
- **Verdict (`High Confidence`)**: Multi-segment stitched edit joining two distinct scenes cleanly at `1.500s`, preserved alongside verified `keyframes-manifest.json`.
- **Lesson**: Always cross-correlate visual `PTS` keyframe transitions against audio waveform/spectrogram continuity before treating short clips as single-take records.

**References:**
- `M07-REF-04`: FFmpeg / FFprobe Stream & PTS Inspection Docs
- `M07-REF-17`: Berkeley Protocol Ch. 5–6
