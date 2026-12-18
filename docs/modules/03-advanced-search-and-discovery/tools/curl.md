# Tool Guide: `curl` (for Search & Archive APIs)

- **Tool Name**: `curl`
- **Purpose**: Inspecting `robots.txt`, `sitemap.xml`, HTTP headers, redirects, RSS feeds, and CDX API JSON endpoints reproducibly from the terminal.
- **Official Documentation**: <https://curl.se/docs/manpage.html> (MIT/curl license)
- **Important Flags**: `-sS`, `-I` (headers only), `--max-time 10`, `--socks5-hostname 127.0.0.1:9050`, `-r <start>-<end>` (HTTP byte-range fetch for Common Crawl WARC slices!).
- **When Appropriate**: Checking `robots.txt`/`sitemap.xml`, fetching structured JSON/XML endpoints cleanly without JS overhead.
- **Limitations & When NOT to Use**: Does not render client-side JavaScript SPA content; use `wget --warc-file` or ArchiveBox for recursive static mirror captures.
- **Associated Labs**: `LAB-03-03`, `LAB-03-04` (`GOSI-OBJ-03`).
- **Last Verified Date**: `2026-12-16`
