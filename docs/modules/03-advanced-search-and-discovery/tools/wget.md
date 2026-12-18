# Tool Guide: `wget`

- **Tool Name**: GNU `wget`
- **Purpose**: Non-interactive CLI downloader supporting polite rate-limited mirroring and native **WARC archive creation (`--warc-file`)** for local evidence preservation.
- **Official Documentation**: <https://www.gnu.org/software/wget/manual/> (GNU GPL v3+)
- **Important Parameters**:
  - `--warc-file=<name>`: Saves raw HTTP requests/responses directly into an ISO 28500 `.warc.gz` container!
  - `--wait=2 --random-wait`: Enforces polite throttling between fetches.
  - `--timeout=15 --tries=2`: Prevents stalled hangs.
  - `--no-parent -r -l 1`: Limits recursive depth strictly within authorized subpaths.
- **Limitations & When NOT to Use**: Cannot execute JavaScript SPAs; never run unrestricted `-r` recursive crawling against external sites without explicit rate limits and scope bounds.
- **Associated Labs**: `LAB-03-03` (`GOSI-OBJ-03`).
- **Last Verified Date**: `2026-12-16`
