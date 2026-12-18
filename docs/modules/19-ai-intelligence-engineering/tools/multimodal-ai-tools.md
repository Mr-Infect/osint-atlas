# Tool Guide: Multimodal AI Pipelines (OpenCV, Tesseract, FFmpeg, Whisper)

- **Official References (Accessed `2026-12-18`)**: OpenCV (Apache 2.0, https://docs.opencv.org/), Tesseract OCR (Apache 2.0, https://tesseract-ocr.github.io/), FFmpeg (LGPL/GPL, https://ffmpeg.org/documentation.html), Whisper (MIT, https://github.com/openai/whisper).
- **Bridge to Module 07**: Reuses Phase 4 image hashing (`osint-phash`), video metadata/frame tooling (`osint-video`), and OCR pipelines (`osint-ocr`) as pre-indexing stages producing provenance-tagged chunks for hybrid RAG retrieval.

## Verification Rule for Multimodal Outputs

Both OCR and Automatic Speech Recognition (Whisper) invent plausible homophones or misread digits on degraded media (`"198.51.100.42"` becoming `"198.51.180.42"`). Always record source frame index/audio timestamp alongside extracted transcripts and mandate visual human verification before quoting extracted numbers in reports.
