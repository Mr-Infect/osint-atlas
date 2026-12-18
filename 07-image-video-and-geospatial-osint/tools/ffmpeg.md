# Tool Guide: FFmpeg

- **Official Documentation:** https://ffmpeg.org/documentation.html
- **License:** LGPLv2.1+ / GPLv2+ (depending on compiled codec flags) | **Last Verified:** `2026-12-17`
- **Host Status:** Verified installed (`/usr/bin/ffmpeg`) | **Associated Labs:** `LAB-07-04`, `LAB-07-05` (`osint-video` wraps FFmpeg cleanly)

## 1. Purpose & Key Forensic Commands
FFmpeg decodes, filters, samples keyframes, strips audio into mono 16 kHz PCM for transcription, and renders audio spectrograms locally without cloud transmission.

```bash
# Command Type: Local processing (verified /usr/bin/ffmpeg)
# Extract ONLY I-frames cleanly without duplicate padding (-vsync vfr):
ffmpeg -y -skip_frame nokey -i clip.mp4 -vsync vfr -frame_pts 1 keyframe_%04d.png
# Extract 16kHz mono WAV + visual spectrogram:
ffmpeg -y -i clip.mp4 -vn -ac 1 -ar 16000 -c:a pcm_s16le audio.wav
ffmpeg -y -i audio.wav -lavfi showspectrumpic=s=800x400 spec.png
```

## 2. Common Pitfalls
- Omitting `-vsync vfr` when filtering frames (`select=gt(scene,0.3)`) causes FFmpeg to emit cloned duplicate frames matching container FPS!
- Using `-ss` *after* `-i` decodes slowly linearly across long videos; place `-ss` *before* `-i` for fast keyframe seeking (while keeping `-frame_pts 1` or `ffprobe` for exact timestamps!).
