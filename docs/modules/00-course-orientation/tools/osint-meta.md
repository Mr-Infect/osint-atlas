# Tool Guide: `osint-meta`

- **Tool Name**: `osint-meta` (`tools/osint_atlas/file_metadata.py`)
- **Purpose**: Safely inspects local files for magic-byte signatures, extension mismatches, PNG dimensions/text chunks, JPEG EXIF/XMP presence, PDF info dictionaries, ZIP path-traversal indicators, and SHA-256 digests using only the Python standard library.
- **Official Repository**: OSINT-ATLAS (`tools/osint_atlas/file_metadata.py`)
- **License**: MIT (`LICENSE-CODE`)
- **Maintenance Status**: Active
- **Supported Operating Systems**: Linux, macOS, Windows (Python >= 3.10)
- **Internal Working Principles**: Reads raw bytes passively without executing embedded macros, rendering PDFs, or spawning external decoders—making it safe for preliminary static triage inside offline containers.
- **Command Syntax**: `osint-meta <target> [-r] [--json]`
- **Example (`Local processing` | `Read-only`)**:
  ```bash
  .venv/bin/osint-meta 00-course-orientation/assets/osint-boundary-diagram.svg --json
  ```
- **Limitations & When NOT to Use**: Extracts structural indicators only; for deep EXIF/GPS/XMP tag parsing in Module 07, pair with **ExifTool** inside an isolated container. Never trust file extensions without verifying magic bytes.
- **Free Alternatives**: `file`, `exiftool`, `pdfinfo`, `strings`.
- **Associated Labs & Objectives**: `lab-00-01`, `lab-00-02` | `GOSI-OBJ-01`, `GOSI-OBJ-03`.
- **References**: Python `zipfile`/`struct` docs (<https://docs.python.org/3/library/>, accessed 2026-12-16).
- **Last Verified Date**: `2026-12-16`
