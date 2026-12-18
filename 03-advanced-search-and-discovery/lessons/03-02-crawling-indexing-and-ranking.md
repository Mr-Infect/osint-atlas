# Lesson 03-02: Crawling, Indexing, and Ranking

- **Lesson ID**: `03-02`
- **Estimated Study Duration**: 120 minutes
- **Prerequisites**: [`03-01`](03-01-search-engine-architecture.md)

## 1. Why Crawling, Tokenization & Ranking Shape Every Investigation

Two queries looking for the exact same corporate report can succeed or fail based entirely on **how documents are tokenized**, **how `robots.txt` and `noindex` tags filter them**, and **how ranking suppresses low-authority pages**. Mastering these internals turns frustrating zero-result searches into surgical discovery.

## 2. Internal Working Principles

### A. Robots Exclusion Protocol (`robots.txt`, RFC 9309) & Meta Directives
- **`/robots.txt`**: Placed at the origin root (`https://domain.example/robots.txt`), declaring `User-agent:`, `Disallow:`, `Allow:`, and `Sitemap:`. It controls **crawling** only. If an external site links to a disallowed URL, Google/Bing may still index the URL slug *without* crawling the page body!
- **`<meta name="robots" content="noindex, nofollow">` or `X-Robots-Tag: noindex`**: Controls **indexing**. A crawler must fetch the page to see `noindex`—and then drops it from search results.

### B. XML Sitemaps (`/sitemap.xml`)
Sites publish machine-readable XML sitemaps (<https://www.sitemaps.org/protocol.html>) listing canonical URLs, `<lastmod>` dates, and sub-sitemaps (`sitemap_index.xml`). For investigators, inspecting a public `sitemap.xml` often surfaces press releases, regional microsites, and PDF directories missed by generic keyword searches.

### C. Tokenization, Normalization & Inverted Indexes
Search engines normalize text before indexing:
- **Case folding & Unicode normalization**: `Café` and `cafe` typically fold to `cafe`; hyphens/punctuation (`SOC-2` vs `SOC 2` vs `SOC2`) are split or stripped at index time! That is why searching `"northwind-transit.example"` in quotes can match `"northwind transit example"` on a page.
- **Stopwords & Stemming**: Common words (`the`, `of`) are down-weighted unless quoted; unquoted `investigating` matches `investigate` and `investigation`.
- **Canonicalization**: When `http://`, `https://`, `www.`, and tracking-parameter variants (`?utm_source=x`) point to identical content, indexers collapse them onto one canonical URL—meaning OSINT URL lists must also be normalized (`osint-url`) to avoid counting duplicates!

### D. Ranking & Personalization Bias
Ranking models weigh query term frequency/BM25, inbound link graph authority, page freshness, mobile usability, **geographic IP location**, and **browser language/account history**. Consequently, an analyst in London searching a generic term sees UK-weighted results unless region/language overrides and isolated non-logged-in profiles are used.

```mermaid
flowchart TD
    URL["Candidate URL"] --> ROB{"Allowed by robots.txt?"}
    ROB -- No --> URLONLY["Uncrawled (URL-only stub or omitted)"]
    ROB -- Yes --> FETCH["Crawler Fetches Document"]
    FETCH --> META{"noindex tag or canonical elsewhere?"}
    META -- Yes --> DROP["Omitted / Merged into Canonical URL"]
    META -- No --> TOK["Unicode Normalize + Tokenize -> Inverted Index"]
```
*Caption: Crawling, `noindex`, Canonicalization, and Tokenization Pipeline (original diagram).*

## 3. Practical Commands & OSINT-ATLAS URL Normalization (`Local processing`)

Normalize messy collected URLs containing tracking parameters (`utm_*`, `fbclid`, fragment hashes, mixed-case hosts) using `osint-url` (`tools/osint_atlas/url_normalizer.py`):

```bash
# Label: Local processing | Read-only
.venv/bin/osint-url "HTTPS://Example.ORG:443/reports/Q4-Audit.pdf?utm_source=newsletter&id=42#page=3"
```
Expected output strips default `:443`, lowercases scheme/host, removes `utm_source`, removes `#page=3`, and sorts remaining query parameters cleanly:
`https://example.org/reports/Q4-Audit.pdf?id=42`.

## 4. Limitations, Common Mistakes & Knowledge Check

- **Mistake**: Assuming `Disallow: /secret/` in `robots.txt` keeps files private—or conversely assuming an indexed URL with zero snippet text contains no content on disk.
- **GOSI Alignment**: `GOSI-OBJ-03`.
- **Questions**:
  1. What is the operational difference between `Disallow: /drafts/` in `robots.txt` and `<meta name="robots" content="noindex">`?
  2. Why does `osint-url` remove `utm_*` query parameters while keeping `id=42`?
- **References**:
  1. RFC 9309 (<https://www.rfc-editor.org/rfc/rfc9309>, accessed 2026-12-16).
  2. Sitemaps XML Protocol (<https://www.sitemaps.org/protocol.html>, accessed 2026-12-16).
  3. RFC 3986 URI Generic Syntax (<https://www.rfc-editor.org/rfc/rfc3986>, accessed 2026-12-16).

**Next Lesson**: [`03-03`: Advanced Search Operators](03-03-advanced-search-operators.md)
