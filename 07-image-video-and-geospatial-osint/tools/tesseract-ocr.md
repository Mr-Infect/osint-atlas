# Tool Guide: Tesseract OCR

- **Official Repository:** https://github.com/tesseract-ocr/tesseract
- **License:** Apache License 2.0 | **Last Verified:** `2026-12-17`
- **Host Status:** Verified installed (`/usr/bin/tesseract`) | **Associated Labs:** `LAB-07-05` (`osint-ocr`)

## 1. Purpose & Important Parameters
Open-source LSTM optical character recognition engine supporting >100 languages via trained `.traineddata` packs.

```bash
# Command Type: Local processing (verified /usr/bin/tesseract)
tesseract document_clean.png stdout --psm 6 -l eng
```
- `--psm 6`: Assumes a single uniform block of text (screenshots/signs). Use `--psm 3` for multi-column pages or `--psm 11` for sparse street signage.
- `-l <lang>`: Always match document script (`eng+spa` for bilingual notices); running `-l eng` on Cyrillic/Spanish mangles diacritics silently.

## 2. Limitations & Error Checks
- Tiny glyphs (`< 18 px` cap height) or dark-mode text fail cleanly without pre-scaling/inversion via `ImageMagick`/`convert`.
- Always verify numeric identifiers, serial codes, and URLs manually (`CER`/`WER` check in `osint-ocr`).
