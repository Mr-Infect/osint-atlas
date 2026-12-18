# Lesson 03-11: Search Monitoring and RSS

- **Lesson ID**: `03-11`
- **Estimated Study Duration**: 95 minutes
- **Prerequisites**: [`03-10`](03-10-research-pivoting-and-source-discovery.md)

## 1. Why Passive Feed Monitoring Beats Fragile HTML Scraping

Many OSINT requirements are ongoing rather than one-off: tracking regulatory press releases, security advisories (CSIRT/CERT bulletins), public procurement notices, or software release notes. Instead of hammering HTML pages with repeated browser reloads or fragile scrapers, **RSS 2.0** and **Atom (RFC 4287)** feeds deliver structured XML updates cleanly, politely, and often without requiring accounts or JavaScript.

## 2. Internal Working Principles: RSS 2.0, Atom & Search Alerts

- **RSS 2.0 (`<rss><channel><item>`)**: Standard fields include `<title>`, `<link>`, `<pubDate>` (RFC 822 timestamps), `<guid>`, and `<description>`.
- **Atom (`<feed xmlns="http://www.w3.org/2005/Atom"><entry>`)**: Uses ISO 8601 `<updated>`, `<id>`, `<link href="..."/>`, and `<summary>`/`<content>`.
- **Feed Discovery**: Inspect HTML `<head>` for `<link rel="alternate" type="application/rss+xml" ...>` or `<link type="application/atom+xml" ...>`, or check common endpoints (`/feed`, `/rss.xml`, `/atom.xml`)—and remember GitHub repositories expose `.atom` feeds natively (`releases.atom`, `commits.atom`)!
- **Search Monitoring Alerts (e.g., Google Alerts)**: Useful for broad keyword notifications over time, **with two major OPSEC & coverage caveats**: (1) Alerts tied to a personal Google account reveal your investigative keywords to Google and risk account linkage, and (2) alerts miss unindexed deep-web portals and rapid social chatter. Use isolated research accounts only if alerts are strictly necessary, and prefer direct RSS feeds inside local readers (`osint-rss`, Liferea, Thunderbird, FreshRSS).

## 3. Practical Commands & OSINT-ATLAS Utility (`Local processing` | `Read-only`)

Parse, normalize timestamps, and deduplicate local or authorized RSS/Atom XML feeds using `osint-rss` (`tools/osint_atlas/rss_collector.py`):

```bash
# Label: Local processing | Read-only
.venv/bin/osint-rss --input-file 03-advanced-search-and-discovery/labs/lab-03-04-public-document-discovery-and-validation/fixtures/public-notices-feed.xml --json
```
- Normalizes both RSS 2.0 and Atom entries into one canonical JSON schema.
- Deduplicates repeated items across feeds using normalized URL (`osint-url`) + content hash.
- Defaults to `--dry-run` / local file mode and enforces timeouts + scope limits if fetching authorized remote feeds.

## 4. Common Mistakes, Limitations & Knowledge Check

- **Mistake**: Assuming RSS feeds retain complete historical archives. Most feeds serve only the latest 10–50 items—collect and archive snapshots continuously if longitudinal history is required!
- **GOSI Alignment**: `GOSI-OBJ-03`.
- **Questions**:
  1. Why is polling an official agency's `rss.xml` feed safer and cleaner than scraping its HTML homepage every 10 minutes?
  2. What OPSEC and completeness limitations apply to Google Alerts?
- **References**:
  1. RFC 4287: The Atom Syndication Format (<https://www.rfc-editor.org/rfc/rfc4287>, accessed 2026-12-16; IETF Trust).

**Next Lesson**: [`03-12`: Search Result Validation](03-12-search-result-validation.md)
