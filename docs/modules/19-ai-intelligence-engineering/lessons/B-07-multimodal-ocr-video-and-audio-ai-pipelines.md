# Lesson B-07: Multimodal OCR, Video, and Audio AI Pipelines

**Module**: `19-ai-intelligence-engineering` | **Track**: Advanced Supplementary Specialization (`SUPP-AI-B`)  
**Bridge**: Phase 4 Multimedia Tools (`osint-ocr`, `osint-phash`, `osint-video`)

## 1. Converting Multimodal Artifacts into Evidence-Indexed Chunks

OSINT investigations routinely uncover scanned PDFs, archived webpage screenshots, dashcam/public street signage video frames, and recorded press briefings. Multimodal AI pipelines extract textual/visual representations into searchable chunks while enforcing strict uncertainty tags because OCR and speech-to-text models invent believable mistakes.

## 2. Pipeline Architecture

```
[Raw Image / Video / Audio + CAS Hash]
   |-- Image/PDF -> Tesseract OCR / Vision Caption -> Chunk + (page, bbox)
   |-- Video     -> FFmpeg Keyframe Extraction -> Perceptual Hash + OCR -> Chunk + (frame_ts)
   |-- Audio     -> Whisper Transcription -> Chunk + (start_sec, end_sec)
   v
[Case Vector Store + FTS5 Index] -> [Human Visual Verification Before Citation]
```

## 3. Specific Failure Modes of Multimodal Models

- **OCR Character Substitution**: Digit confusions (`198.51.100.42` read as `198.51.180.42` or `O` vs `0` in SHA-256 hex strings) corrupt technical indicator matching cleanly without raising errors.
- **ASR Hallucination During Silence**: Speech recognition models occasionally fabricate generic closing phrases or fluent proper nouns across noisy background static.
- **Visual-Language Confabulation**: Vision-language models guess illegible street signs from surrounding priors rather than reporting `[illegible]`.

**Engineering Rule**: Store original media coordinates (`frame_index`, `bbox`, `audio_ts`), attach `modality_extraction_uncertain=true`, and require visual human inspection before publishing OCR-derived registry numbers or transcriptions as primary findings.

## 4. Authoritative References

1. Radford, A. et al. "Robust Speech Recognition via Large-Scale Weak Supervision" (Whisper). *ICML* 2023. https://arxiv.org/abs/2212.04356 (Accessed 2026-12-18).
2. Tesseract OCR Engine Documentation. https://tesseract-ocr.github.io/ (Accessed 2026-12-18).
