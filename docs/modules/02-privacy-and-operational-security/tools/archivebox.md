# Tool Guide: ArchiveBox

- **Tool Name**: ArchiveBox
- **Purpose**: Self-hosted open-source web archiving platform capturing full HTML/DOM, screenshots, PDFs, Media, and standardized ISO 28500 **WARC** files locally—serving as a free, private alternative to external capture SaaS tools.
- **Official Repository**: <https://github.com/ArchiveBox/ArchiveBox>
- **License**: MIT
- **Maintenance Status**: Active
- **Supported Operating Systems**: Linux, macOS, Windows (via Docker or Python venv)
- **Architecture & Internal Working Principles**: Orchestrates multiple independent extractors (`wget`, headless Chromium PDF/DOM/screenshot, `yt-dlp`, readability text) per archived URL and stores timestamped immutable snapshots in a local SQLite index + structured filesystem.
- **Installation (`Environment modification`)**: `docker pull archivebox/archivebox` or `pip install archivebox` inside an isolated `.venv`.
- **Practical Commands (`Environment modification` / `External network request` when targeting external URLs; offline-capable on local test URLs)**:
  ```bash
  # Initialize a case archive directory and snapshot a local lab URL
  archivebox init --setup
  archivebox add 'http://127.0.0.1:8765/'
  ```
- **Output Interpretation**: Each snapshot creates `output.html`, `dom.html`, `screenshot.png`, and headers; hash the snapshot directory with `osint-manifest create` for chain of custody.
- **Limitations & When NOT to Use**: Headless Chrome archival inside ArchiveBox uses real browser rendering—never point it directly at hostile URLs from an unisolated personal laptop; run ArchiveBox inside an isolated VM/container!
- **Free Alternatives**: `SingleFile` browser extension, `wget --warc-file`, `monolith`.
- **Associated Labs**: `LAB-02-06` (`GOSI-OBJ-02`, `SEC497-S1-04`).
- **Last Verified Date**: `2026-12-16`
