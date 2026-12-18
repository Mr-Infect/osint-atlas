# Lesson 07-09: OCR and Document Image Analysis

**Lesson ID:** `07-09` | **Estimated Duration:** 75 minutes | **Prerequisites:** `07-02`, Module 04 (`04-09`, `04-12`)

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Explain the end-to-end **Optical Character Recognition (OCR)** pipeline: layout segmentation, binarization/deskewing, line slicing, and LSTM/attention character decoding (**Tesseract 4/5**, **OCRmyPDF**).
2. Configure key **Tesseract PSM** (Page Segmentation Modes) for scanned contracts (`--psm 3`), single columns, vs sparse street signs (`--psm 6`/`--psm 11`) cleanly.
3. Compute **Character Error Rate (CER)** and **Word Error Rate (WER)** mathematically to measure OCR reliability before ingesting text into databases.
4. Detect deceptive **mixed-script homoglyphs** and missing-digit errors (`0` vs `O`, `1` vs `l`, `8` vs `B`) requiring mandatory human verification on numbers and identifiers!

---

## 1. Why Raw Screenshots Ruin OCR Accuracy
Running Tesseract blindly on a low-resolution social media screenshot produces gibberish (`lNV0ICE #8841 -> INV0lCE #B841`) for four predictable reasons:
1. **Insufficient DPI / Pixel Height**: LSTM recognizers expect lowercase glyphs roughly **`20–35` pixels tall** (~`300 DPI` equivalent). Upscaling tiny compressed thumbnails (`2x`–`3x` via ImageMagick before OCR) improves character boundary separation noticeably—though blurry pixels remain irreversible!
2. **Dark Mode & Gradient Backgrounds**: White text on dark UIs or noisy brick street walls breaks simple global thresholding unless inverted (`-negate`) or adaptively binarized cleanly.
3. **Wrong Page Segmentation (`--psm`)**: Default multi-column layout detection scrambles single-line license plates, chart labels, or receipt tables.
4. **Language Model Bias (`-l eng`)**: English LSTM dictionaries "autocorrect" foreign street names, synthetic `.example` identifiers, or arbitrary serial codes into real English dictionary words!

---

## 2. Quantifying Accuracy: CER and WER (Worked Example)
Using Levenshtein edit distance at character level ($S_c$ substitutions, $D_c$ deletions, $I_c$ insertions over $N_{\text{chars}}$ ground-truth characters) or word level ($N_{\text{words}}$):

$$\text{CER} = \frac{S_c + D_c + I_c}{N_{\text{chars}}}, \qquad \text{WER} = \frac{S_w + D_w + I_w}{N_{\text{words}}}$$

### Worked Calculation
- **Ground Truth**: `"INV 8042 PAID"` (`13` chars including spaces; `3` words)
- **OCR Output**: `"INV B042 PAID"` (`1` character substitution `8 -> B`; `1` word substituted `8042 -> B042`)
- **Result**: $\text{CER} = \frac{1}{13} = \mathbf{7.7\%}$, while $\text{WER} = \frac{1}{3} = \mathbf{33.3\%}$! Notice how a single-character misread on an invoice ID ruins database linkage cleanly (`WER = 33%`!) even though character accuracy looks >92%!

```bash
# Command Type: Local processing (verified binary /usr/bin/tesseract)
# Inspect English OCR on clean synthetic document with PSM 6 (uniform text block):
tesseract doc.png stdout --psm 6 -l eng
```

---

## 3. Practical Hygiene: Searchable Archives (`OCRmyPDF`)
For scanned PDF public filings (`LAB-07-05` / `03-06`), **`OCRmyPDF`** overlays a searchable hidden text layer while leaving untouched original pixels visible (preventing silent OCR corruption from replacing the visual evidence!). Always preserve original images alongside OCR transcripts and human-audit every financial figure, URL, and selector!

---

## 4. Knowledge Check
1. **Why can a low overall CER (`~3%`) still corrupt an OSINT identity or corporate-filing ingestion pipeline catastrophically?**
   - *Answer*: High-entropy tokens (invoice numbers, IPv4 octets, emails, license IDs) contain zero linguistic redundancy—a single `0 -> O` or `8 -> B` character slip breaks exact joins (`high WER` on IDs) even when surrounding prose reads accurately.
2. **Which Tesseract flag improves accuracy when OCR'ing a tight single-block screenshot or cropped sign instead of a multi-column magazine page?**
   - *Answer*: Setting `--psm 6` (uniform block of text) or `--psm 11` (sparse text) rather than automatic full-page column layout (`--psm 3`).

---

## 5. Key Takeaways & References
- Preprocess cleanly (scale up low-res crops, invert dark mode, choose matching `--psm`), measure CER/WER, and manually audit identifiers & numbers.

**References:**
- `M07-REF-05`: Tesseract OCR Documentation (https://github.com/tesseract-ocr/tesseract)
- `M07-REF-06`: OCRmyPDF Documentation (https://github.com/ocrmypdf/OCRmyPDF)

**Next Recommended Lesson:** [07-10: Audio Analysis and Transcription](07-10-audio-analysis-and-transcription.md)
