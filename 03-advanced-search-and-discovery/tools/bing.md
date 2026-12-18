# Tool Guide: Microsoft Bing (for OSINT Discovery)

- **Tool Name**: Microsoft Bing
- **Purpose**: Independent large web index frequently surfacing pages, regional subdomains, or cached snippets ranked differently or omitted by Google.
- **Official Documentation**: <https://support.microsoft.com/en-us/topic/advanced-search-options-b92e25f1-0085-4271-bdf9-14a87230d150>
- **Supported Operators**: `site:`, `filetype:`, `intitle:`, `inbody:`, `contains:`, `"..."`, `-`, `OR` / `NOT`.
- **When Appropriate**: Cross-checking Google blind spots, discovering additional subdomains, and comparing index coverage via `osint-search-compare`.
- **Limitations & When NOT to Use**: Shares underlying web index with DuckDuckGo (less diversity when paired only with DDG); verify live/archived URLs directly before citing snippets.
- **Alternatives**: Google Search, Brave Search.
- **Associated Labs**: `LAB-03-02` (`GOSI-OBJ-03`).
- **Last Verified Date**: `2026-12-16`
