# Lesson 02-09: Safe Document Handling and Metadata

- **Lesson ID**: `02-09`
- **Estimated Study Duration**: 120 minutes
- **Prerequisites**: [`02-08`](02-08-research-environment-isolation.md)

## 1. Why Documents Are Dual-Edged in OSINT

Documents—PDFs, Office files (`.docx`, `.xlsx`, `.pptx`), JPEGs, and PNGs—are goldmines for OSINT *and* top vectors for investigator compromise and accidental self-doxxing:
1. **Inbound Risk (Collected Documents)**: Downloaded PDFs or Office files can trigger automatic outbound HTTP/SMB/DNS requests (remote templates, external hyperlinks, tracking images), execute JavaScript/macros, or exploit parser bugs in viewers.
2. **Outbound Risk (Your Own Shared Reports)**: Exporting a screenshot, PDF report, or sample photo without stripping metadata can leak **your username, workstation hostname, software version, printer path, edit history, or GPS coordinates** directly to clients or adversaries!

## 2. Internal Working Principles of Metadata Storage

### JPEG / TIFF EXIF & XMP
Cameras and smartphones embed **EXIF** (Exchangeable Image File Format) and **XMP** XML blocks inside `APP1` JPEG segments: device make/model (`Canon`, `iPhone`), shutter parameters, software (`Adobe Photoshop`, `GIMP`), original timestamps, **embedded thumbnails** (which can preserve uncropped versions of a cropped image!), and **GPS latitude/longitude/altitude**.

### PNG Chunks (`tEXt`, `iTXt`, `zTXt`)
PNG files do not typically use EXIF `APP1` blocks (though modern specs support `eXIf`), instead storing arbitrary key-value strings in **`tEXt` / `iTXt` / `zTXt` chunks**—frequently containing `Software`, `Author`, `Creation Time`, or `Comment` left by screenshot tools.

### PDF Information Dictionary & XMP Streams
PDFs contain:
- **Trailer `/Info` dictionary**: `/Author`, `/Creator` (e.g., `Microsoft Word`), `/Producer` (e.g., `macOS Quartz PDFContext`), `/CreationDate`, `/ModDate`.
- **XMP Metadata Stream**: XML block inside the PDF body.
- **Incremental Updates**: PDFs edited and saved normally append new objects at the end while leaving *old revisions* (and sometimes unredacted text underneath black rectangles!) intact unless flattened/rebuilt!

### Office Open XML (`.docx`, `.xlsx`, `.pptx`)
Modern Office documents are **ZIP archives** containing XML files: `docProps/core.xml` (`dc:creator`, `cp:lastModifiedBy`, timestamps) and `docProps/app.xml` (company name, total editing time, application version), plus `word/_rels/*.rels` which can contain external HTTP/SMB relationship targets!

## 3. Manual Safe-Handling & Redaction Workflow

```mermaid
flowchart LR
    D["Downloaded Document"] --> H["1. SHA-256 Hash Raw File (osint-hash)"]
    H --> I["2. Inspect Inside --network=none Compartment (osint-meta / exiftool)"]
    I --> S{"External URI / Script / Macro Indicators?"}
    S -- Yes --> Q["Quarantine / Inspect Text & Structure Only (Never Open in GUI)"]
    S -- No --> V["Convert / View in Isolated VM"]
    R["Outgoing Report / Image"] --> STRIP["Strip EXIF/tEXt/Info Metadata (osint-redact / exiftool -all=)"]
    STRIP --> VER["Re-Verify Clean Output with osint-meta"]
```
*Caption: Inbound Document Triage & Outbound Metadata Redaction Workflow (original diagram).*

## 4. Practical Commands & OSINT-ATLAS Utility (`Local processing`)

Inspect and redact supported metadata using OSINT-ATLAS's local `osint-redact` utility (`tools/osint_atlas/metadata_redactor.py`):

```bash
# Label: Local processing | Read-only
# Inspect metadata before redaction
.venv/bin/osint-meta 02-privacy-and-operational-security/labs/lab-02-05-document-metadata-and-safe-handling/fixtures/leaky-photo.jpg --json

# Label: Local processing | Environment modification (writes clean copy to out/)
# Strip JPEG APPn/EXIF/XMP segments or PNG tEXt chunks safely into a new output file
.venv/bin/osint-redact strip input.png --output clean.png
```

With **ExifTool** (when installed in an isolated VM):
```bash
# Label: Local processing | Read-only
exiftool -a -u -g1 suspicious.pdf

# Label: Local processing | Environment modification (strips metadata into a new file)
exiftool -all= -o clean-report.jpg original-report.jpg
```
- `-a`: Allow duplicate tags (catches hidden multi-location metadata).
- `-g1`: Group tags by specific IFD/location (`EXIF`, `XMP`, `PDF`, `ICC_Profile`).
- `-all=`: Removes all writable metadata tags.

## 5. Common Mistakes, Limitations & Troubleshooting

- **Mistake 1: Drawing black boxes over text in a PDF editor without true redaction.** Underlying text streams often remain copy-pasteable inside the PDF! True redaction requires flattening pages to bitmaps or using dedicated redaction scrubbing, then verifying with `pdftotext` or `strings`.
- **Mistake 2: Running `exiftool -all=` on a PDF.** ExifTool removes PDF metadata incrementally—meaning the old metadata *still remains recoverable inside the PDF file bytes* unless linearized/re-rendered (`qpdf --linearize` or printing to a clean PDF)!
- **Mistake 3: Forgetting embedded JPEG thumbnails.** Stripping GPS tags while leaving an old EXIF thumbnail intact can leak pre-crop imagery; `-all=` removes the embedded thumbnail too.

## 6. Ethical & Legal Boundaries

Never strip metadata from **raw collected evidence** (`evidence/raw/`)—preserve originals untouched with SHA-256 hashes! Apply metadata stripping **only** to *derived outgoing reports/attachments* you author or share externally (`ETHICS.md`).

## 7. Practical Laboratory & Knowledge Checks

Complete [`LAB-02-05`: Document Metadata and Safe Handling](../labs/lab-02-05-document-metadata-and-safe-handling/README.md).

**Knowledge Check**:
1. Why can `exiftool -all=` on a PDF fail to permanently remove sensitive `/Author` strings from raw file bytes?
2. What danger does `word/_rels/document.xml.rels` inside a `.docx` file pose when opened on a networked host?
3. Why must raw collected evidence never be metadata-stripped in place?

## 8. Certification Alignment & References

- **GOSI Alignment**: `GOSI-OBJ-02`, `GOSI-OBJ-03`, `SEC497-S1-02`, `SEC497-S2-03`.
- **References**:
  1. ExifTool Official Documentation & PDF Caveats (<https://exiftool.org/TagNames/PDF.html>, accessed 2026-12-16).
  2. REMnux Document Analysis Tools (<https://docs.remnux.org/>, accessed 2026-12-16).

**Next Lesson**: [`02-10`: Canary Tokens and Tracking Mechanisms](02-10-canary-tokens-and-tracking-mechanisms.md)
