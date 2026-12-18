# Tool Guide: Wayback Machine (Internet Archive)

- **Tool Name**: Wayback Machine & CDX Server API
- **Purpose**: Historical web archive (1996–present) providing timestamped snapshots and a continuous CDX metadata API (`https://web.archive.org/cdx/search/cdx`) for tracking page edits, deletions, and domain ownership changes.
- **Official Documentation**: <https://github.com/webrecorder/pywb/wiki/CDX-Server-API>
- **Access & Rate Limits**: Free public access; unthrottled bursts trigger HTTP `429` or temporary blocks—always apply delays and filter with `collapse=digest` and `filter=statuscode:200`.
- **Practical Offline Companion**: `osint-archive cdx <file.json>` inspects saved CDX JSON arrays locally.
- **Important Parameters**: `url=domain.example/*`, `output=json`, `fl=timestamp,original,statuscode,mimetype,digest`, `collapse=digest`. Append `id_` after the timestamp (`.../web/20240512143022id_/https://...`) to fetch unmodified raw archived HTML without injected Wayback toolbar scripts!
- **Limitations & When NOT to Use**: Gaps occur when sites restricted crawling or requested archive exclusion; never cite Wayback UI rendering quirks without checking raw HTML.
- **Associated Labs**: `LAB-03-03` (`GOSI-OBJ-03`, `GOSI-OBJ-01`).
- **Last Verified Date**: `2026-12-16`
