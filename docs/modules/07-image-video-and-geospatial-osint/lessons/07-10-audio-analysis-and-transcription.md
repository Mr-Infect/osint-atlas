# Lesson 07-10: Audio Analysis and Transcription

**Lesson ID:** `07-10` | **Estimated Duration:** 75 minutes | **Prerequisites:** `07-07`, `07-09`

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Explain **digital audio parameters**: sampling rate (Nyquist-Shannon $f_s \ge 2 f_{\max}$), PCM bit depth (dynamic range $\approx 6.02 \cdot b\text{ dB}$), and mono/stereo channels.
2. Contrast **time-domain waveforms** (amplitude vs time, clipping, silence splices) with **frequency-domain STFT spectrograms** (frequency vs time vs energy).
3. Detect frequency cutoff boundaries (confirming low-bitrate transcoding masquerading as lossless studio audio!) and background acoustic cues safely.
4. Run speech transcription (`Whisper` concepts + WER validation) and **multilingual translation validation** without allowing LLM hallucinated loops on silent noise!

---

## 1. Time Domain vs. Frequency Domain (Fourier & Spectrograms)
- **Waveform**: Amplitude $x(t)$ vs time. Reveals clipping (flat top saturation), abrupt room-tone silence drops (manual cuts replacing background noise with pure `0.0` digital silence!), and sudden ambient floor shifts across spliced segments.
- **Discrete Fourier Transform (`DFT` / `FFT`) & Spectrogram (`STFT`)**: Breaks overlapping short time windows (e.g., 25 ms frames) into frequency power spectra over time:
  - By **Nyquist's Theorem**, sampling at $f_s = 16{,}000\text{ Hz}$ captures frequencies strictly below $8{,}000\text{ Hz}$.
  - If a `"48 kHz lossless master WAV"` shows a dead flat energy cliff above `11 kHz` in `Audacity` or an FFmpeg spectrogram, it was **upsampled from a heavily compressed lossy MP3/phone voice note**!

```bash
# Command Type: Local processing (verified binaries /usr/bin/ffmpeg and /usr/bin/ffprobe)
# Extract 16kHz mono PCM audio cleanly for inspection & transcription:
ffmpeg -y -i clip.mp4 -vn -ac 1 -ar 16000 -c:a pcm_s16le audio_16k.wav
# Generate spectrogram image locally without needing a GUI:
ffmpeg -y -i audio_16k.wav -lavfi showspectrumpic=s=960x480 spectrogram.png
```

---

## 2. Speech Recognition (`Whisper`) & Translation Validation Risks
Local CPU-compatible ASR models like **Whisper (`tiny`/`base`/`small` CPU tiers)** transcribe multilingual speech offline without sending sensitive recordings to cloud APIs. Yet investigators must enforce strict safeguards:
1. **Hallucination During Silence or Music**: Encoder-decoder sequence models routinely fabricate plausible sentences (`"Thanks for watching!"`, repeated boilerplate) over silent gaps or wind noise! Always inspect timestamps against the actual waveform!
2. **Proper Nouns & Technical Names**: ASR consistently misspells synthetic names, street names, and `.example` domains cleanly—verify WER explicitly (`07-09`) by listening personally to cited timestamp clips.
3. **Never Trust Single-Pass Auto-Translation**: Translate critical speech with explicit speaker diarization + human bilingual/glossary review (`03-09`) because nuance reversals ("did *not* deploy") alter intelligence findings completely.

---

## 3. Knowledge Check
1. **An unedited WAV claimed to come from a `48 kHz` field recorder displays a sharp horizontal spectral cliff above `7.5 kHz` (`~15–16 kHz` sampling equivalent). What occurred?**
   - *Answer*: The audio previously passed through low-bandwidth telephony/voice compression (~16 kHz effective bandwidth) and was later upsampled into a 48 kHz container.
2. **Why must analysts listen directly to extracted timestamps after running local Whisper transcription?**
   - *Answer*: Sequence-to-text models hallucinate phantom words across silence/noise and routinely corrupt critical named entities, numbers, and negations (`high WER on rare entities`).

---

## 4. Key Takeaways & References
- Check waveforms (`0.0` digital dead-air cuts) and spectrograms (`frequency cutoffs`) before relying on container sample rate labels.
- Verify ASR transcripts aurally on evidentiary quotes and audit translations conservatively.

**References:**
- `M07-REF-04`: FFmpeg Audio Filters (`showspectrumpic`, `aresample`)
- `M07-REF-08`: OpenAI Whisper (https://github.com/openai/whisper)

**Next Recommended Lesson:** [07-11: Synthetic Media and Content Provenance](07-11-synthetic-media-and-content-provenance.md)
