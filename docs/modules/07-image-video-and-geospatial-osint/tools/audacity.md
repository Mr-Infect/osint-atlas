# Tool Guide: Audacity

- **Official Documentation:** https://manual.audacityteam.org/
- **License:** GPLv3 | **Last Verified:** `2026-12-17`
- **Associated Labs:** `LAB-07-04`, `LAB-07-05` (`FFmpeg showspectrumpic` provides headless CLI alternative)

## 1. Purpose & Audio Forensics Applications
Multi-track open-source audio editor providing side-by-side **Waveform (dB/linear)** and **Short-Time Fourier Transform (`STFT`) Spectrogram** views for checking silence splices (`0.0` digital noise floor gaps), abrupt room-tone jumps, and low-bitrate cutoff frequencies.

## 2. Best Practices & Alternatives
- Inspect untouched copies strictly (`File -> Open` on read-only workspace copy).
- **Headless / Lightweight Alternative**: `ffmpeg -i audio.wav -lavfi showspectrumpic=s=960x480 spec.png` generates static spectral evidence cleanly on headless Linux systems.
