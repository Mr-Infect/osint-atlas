# Expected Results — LAB-07-04

- `inspect`: `video_codec="h264"`, `audio_codecs=["aac"]`, `frame_count >= 25`, `format_tags.creation_time == "2026-11-10T12:00:00Z"`.
- `keyframes`: extracts `>= 2` PNG keyframes with valid `keyframes-manifest.json` and detectable `pHash` transition across scenes.
