# SOP: Audio Transcription & Validation

1. **Extract Uncompressed Mono PCM (`16 kHz`)**: Run `ffmpeg -i input -vn -ac 1 -ar 16000 -c:a pcm_s16le` locally (`zero cloud transmission`).
2. **Inspect Spectrogram (`showspectrumpic`)**: Verify real frequency bandwidth vs low-bitrate up-sampling cliffs and check waveform silence cuts.
3. **Identify Language Before Decoding**: Specify language code explicitly where known (`--language es`) to prevent erratic code-switching guesses.
4. **Measure Error & Audit Quotes Personally (`CER`/`WER` via `osint-ocr` metrics)**: Listen directly to timestamps covering named entities, figures, and negations (`not`, `never`); discard Whisper silence hallucinations.
