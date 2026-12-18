# Tool Guide: OpenAI Whisper (Local CPU Transcription)

- **Official Repository:** https://github.com/openai/whisper
- **License:** MIT License | **Last Verified:** `2026-12-17`
- **Associated Labs:** `LAB-07-05` (`optional` CPU inference; C++ port `whisper.cpp` runs fast in `< 1 GB` RAM on CPU)

## 1. Purpose & Offline Hardware Budgeting
Transformer-based multilingual automatic speech recognition (ASR) running fully offline without leaking sensitive audio to commercial cloud APIs.
- **CPU RAM Budget**: `tiny` (`~39M` params, ~1 GB RAM) and `base` (`~74M` params, ~1 GB RAM) run cleanly on 4–8 GB student laptops (`whisper.cpp` quantized models run even leaner!).

## 2. Critical Error Modes (`07-10`)
- **Silence Hallucinations**: Over dead air, background wind, or music, Whisper frequently emits repeated phantom phrases (`"Subscribe to our channel"`). Pair with **Voice Activity Detection (`VAD`)** or manual listening (`audio-transcription-validation.md`).
- Measure **Word Error Rate (`WER`)** cleanly via `osint-ocr wer` before citing numbers or proper nouns.
