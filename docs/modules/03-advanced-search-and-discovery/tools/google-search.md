# Tool Guide: Google Search (for OSINT Discovery)

- **Tool Name**: Google Search
- **Purpose**: Largest general-purpose web and PDF/document search index for discovering public filings, subdomains, date-bounded articles (`before:`, `after:`), and external mentions.
- **Official Documentation**: <https://developers.google.com/search/docs/monitor-debug/search-operators/all-search-site>
- **License / Access**: Free public web search (rate-limited; no unauthenticated bulk API; Custom Search JSON API has paid tiers/free 100 queries/day quota)
- **Supported Operators (Verified 2026-12-16)**: `site:`, `filetype:`, `intitle:`, `inurl:`, `before:`, `after:`, `"..."`, `-`, `OR`.
- **Retired Operators (DO NOT USE)**: `cache:` (retired Sept 2024), `link:` (deprecated 2017), `+`, `info:`.
- **When Appropriate**: Broad discovery of corporate reports, government `.gov` PDFs, and date-bounded news/press releases.
- **Limitations & When NOT to Use**: Heavy geo/language personalization, silent ~32-word limit, ~300–400 result pagination cap, and frequent CAPTCHAs over Tor/VPN exits. Never use as proof of absence or to verify historical deletions (`cache:` no longer exists—use Wayback Machine).
- **Alternatives**: Brave Search, Bing, Common Crawl.
- **Associated Labs**: `LAB-03-01`, `LAB-03-02`, `LAB-03-04` (`GOSI-OBJ-03`).
- **Last Verified Date**: `2026-12-16`
