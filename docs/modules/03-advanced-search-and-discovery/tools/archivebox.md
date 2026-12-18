# Tool Guide: ArchiveBox (for Search Preservation)

- **Tool Name**: ArchiveBox
- **Purpose**: Self-hosted web preservation engine capturing discovered pages locally into HTML, DOM, PDF, screenshot, and WARC artifacts so volatile search results remain verifiable if deleted later.
- **Official Repository**: <https://github.com/ArchiveBox/ArchiveBox> (MIT License)
- **When Appropriate**: Preserving high-value discovered pages and documents locally during an active case without leaking URLs to public cloud archive queues.
- **Limitations & When NOT to Use**: Runs headless browser extractors internally—always deploy inside an isolated VM/container for untrusted target URLs.
- **Associated Labs**: `LAB-03-03`, `LAB-03-04` (`GOSI-OBJ-03`, `GOSI-OBJ-01`).
- **Last Verified Date**: `2026-12-16`
