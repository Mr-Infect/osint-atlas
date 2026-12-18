# Tool Guide: RSS & Atom Readers (`osint-rss`, Liferea, Thunderbird, FreshRSS)

- **Tool Name**: RSS / Atom Syndication Tools
- **Purpose**: Structured XML polling of newsrooms, regulatory agencies, CERT advisories, and repository releases without fragile HTML scraping or tracking-heavy search alerts.
- **Specifications**: RSS 2.0 & Atom (RFC 4287: <https://www.rfc-editor.org/rfc/rfc4287>).
- **Practical Commands (`Local processing` | `Read-only`)**:
  ```bash
  .venv/bin/osint-rss --input-file feed.xml --json
  ```
- **Decision Matrix**: Use **RSS/Atom** whenever a source publishes a feed (`<link rel="alternate" type="application/rss+xml">`); use search engine alerts only as a secondary net via isolated research accounts.
- **Limitations & When NOT to Use**: Feeds normally expose only the newest 10–50 items, not historical backlogs.
- **Associated Labs**: `LAB-03-04` (`GOSI-OBJ-03`).
- **Last Verified Date**: `2026-12-16`
