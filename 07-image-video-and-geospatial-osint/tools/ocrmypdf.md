# Tool Guide: OCRmyPDF

- **Official Repository:** https://github.com/ocrmypdf/OCRmyPDF
- **License:** MPL-2.0 (weak copyleft; optional peripheral components under separate permissive licenses) | **Last Verified:** `2026-12-17`
- **Associated Labs:** `LAB-07-05` (`optional` archival PDF tool; single-image labs use installed `tesseract` + `osint-ocr`)

## 1. Purpose & Architecture
Wraps Tesseract OCR, Ghostscript/qpdf, and Unpaper to inject a transparent searchable text layer beneath scanned PDF pages while retaining visual page images intact as PDF/A archival copies.

```bash
# Command Type: Local processing (optional CLI install via pipx/apt)
ocrmypdf --deskew --rotate-pages --sidecar transcript.txt scanned_filing.pdf searchable_filing.pdf
```

## 2. Limitations
- `--sidecar transcript.txt` extracts searchable text without editing original visual evidence; still audit numeric corporate IDs manually (`07-09`) because OCR never guarantees 0% CER.
- Never replace raw scanned PDFs with re-rendered lossy JPEGs (`--redo-ocr` vs `--force-ocr` tradeoffs).
