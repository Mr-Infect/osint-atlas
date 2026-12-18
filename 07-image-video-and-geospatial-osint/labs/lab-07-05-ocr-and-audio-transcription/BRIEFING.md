# Briefing — LAB-07-05

Automated OCR and ASR transcripts regularly introduce numeric and proper-noun errors (`0` vs `O`, `8` vs `B`, `kestrel-audit` -> `castrol-audit`). In `lab-work/lab-07-05/`, run real Tesseract extraction on a synthetic notice PNG, extract a spectrogram from a synthetic `16 kHz` WAV tone clip via `FFmpeg`, and benchmark raw vs manually corrected `CER`/`WER` scores.
