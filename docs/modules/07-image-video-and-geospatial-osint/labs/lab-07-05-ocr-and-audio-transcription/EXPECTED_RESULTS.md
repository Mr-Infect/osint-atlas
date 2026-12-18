# Expected Results — LAB-07-05

- Tesseract OCR reads `"NORTHWIND AUDIT"` and `"8042"` cleanly (`CER <= 0.15`) from rendered PNG.
- Noisy ASR transcript check computes exact non-zero `CER`/`WER` that drops to `0.0` upon human correction.
- Valid `16 kHz` WAV and spectrogram PNG generated locally.
