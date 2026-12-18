# Tool Guide: ExifTool

- **Tool Name**: ExifTool
- **Purpose**: Comprehensive metadata reader and writer supporting EXIF, IPTC, XMP, GPS, PDF, Office XML, and video/audio containers.
- **Official Documentation**: <https://exiftool.org/>
- **License**: Dual-licensed under GNU GPL v1+ or Artistic License
- **Maintenance Status**: Active (maintained by Phil Harvey)
- **Supported Operating Systems**: Linux, macOS, Windows
- **Architecture & Internal Working Principles**: Pure Perl binary parser decoding hundreds of proprietary and standard container tag tables (`EXIF`, `MakerNotes`, `XMP`, `PDF`, `QuickTime`) without launching viewer renderers.
- **Installation (`Environment modification`)**: `sudo apt install -y libimage-exiftool-perl` (Ubuntu/Debian/Kali) or `brew install exiftool` (macOS).
- **Important Parameters**:
  - `-a`: Allow duplicate tag names across multiple metadata groups.
  - `-u`: Show unknown tags.
  - `-g1`: Group output by specific metadata location (`EXIF`, `XMP`, `PDF`, `Composite`).
  - `-all=`: Strip all writable metadata (for **outgoing** authored deliverables only—never raw evidence!).
  - `-o <clean_file>`: Write stripped output to a new file instead of overwriting original (`-overwrite_original` destroys backup!).
- **Practical Commands (`Local processing`)**:
  ```bash
  # Read-only inspection of all grouped tags
  exiftool -a -u -g1 image.jpg

  # Strip metadata into a clean outgoing copy (non-destructive)
  exiftool -all= -o clean-outgoing.jpg original.jpg
  ```
- **Output Interpretation**: Check `Create Date`, `GPS Position`, `Software`, `Author`, `CreatorTool`, and `ThumbnailImage`.
- **Limitations & When NOT to Use**: **Critical PDF Limitation** — ExifTool edits PDFs *incrementally*, meaning old `/Author` or `/Producer` metadata often remains recoverable in raw PDF bytes! For true PDF scrubbing, linearize (`qpdf`) or re-render pages safely. When `exiftool` is unavailable on lightweight hosts, use OSINT-ATLAS's zero-dependency `osint-meta` and `osint-redact` for PNG/JPEG triage.
- **Free Alternatives**: `osint-meta` / `osint-redact`, `mat2` (Metadata Anonymisation Toolkit), `pdfinfo`.
- **Associated Labs**: `LAB-02-05` (`GOSI-OBJ-02`, `GOSI-OBJ-03`).
- **Last Verified Date**: `2026-12-16`
