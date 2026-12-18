# Lesson 03-01: Search Engine Architecture

- **Lesson ID**: `03-01`
- **Estimated Study Duration**: 120 minutes
- **Prerequisites**: [Module 02](../../02-privacy-and-operational-security/README.md)

## 1. What a Search Engine Is and Why Its Architecture Matters to OSINT

When an analyst types a query into Google, Bing, DuckDuckGo, or Brave Search, the engine is **not** scanning the live internet in real time. It queries a pre-built, distributed database—an **index**—constructed days, weeks, or months earlier by automated crawlers. Understanding search engine internals explains *why* existing public pages sometimes fail to appear, why deleted pages linger in search snippets, and why two analysts querying the exact same words from different cities receive different answers.

## 2. Internal Working Principles & Architecture

Every major web search engine consists of four decoupled pipelines:

```mermaid
flowchart LR
    U["Seed URLs / Sitemaps / Links"] --> C["1. Distributed Crawler (Fetches HTML/PDF obeying robots.txt)"]
    C --> R["2. Renderer & Extractor (Executes JS, Tokenizes Text, Canonicalizes URLs)"]
    R --> I["3. Inverted Index & Metadata Store (Sharded Across Datacenters)"]
    Q["Analyst Query"] --> P["4. Query Parser + Ranker (Rewrites, Filters, Personalizes)"]
    I --> P
    P --> SERP["Search Engine Results Page (SERP)"]
```
*Caption: Four-Stage Web Search Engine Architecture (original diagram).*

1. **Crawling Pipeline**: Discovers URLs via links, XML sitemaps, and submissions; prioritizes "crawl budget" toward authoritative/frequently updated domains; fetches HTTP responses while checking `robots.txt`.
2. **Rendering & Extraction Pipeline**: Parses HTML DOM (often using a delayed headless Chromium rendering queue for JavaScript-heavy Single-Page Applications), extracts text from PDFs/DOCX, normalizes Unicode, and deduplicates near-identical mirrors via canonical tags (`<link rel="canonical">`).
3. **Inverted Index**: Maps each normalized **token** (word or stem) to posting lists of `(document_id, field_weight, position_offsets)`. Searching `"northwind civic transit"` intersects posting lists where `northwind`, `civic`, and `transit` appear at adjacent positions (`p`, `p+1`, `p+2`).
4. **Query Parsing & Ranking**: Parses operators (`site:`, `filetype:`), expands synonyms unless quoted, applies freshness/authority scoring, filters spam/legal removals, and injects regional/language personalization.

## 3. Critical OSINT Distinction: Discovery vs. Coverage

- **Absence of Evidence ≠ Evidence of Absence**: If `site:target.example "audit"` returns zero hits, that does **not** prove the word never appears on `target.example`. The page may be blocked by `robots.txt`, require form POST submission ("Deep Web"), sit behind heavy client-side JavaScript beyond crawl budget, or simply not be indexed yet.
- **Snippet vs. Live Truth**: A search snippet may show text from a cached crawl taken two weeks ago even after the page was edited or removed. Always verify the live page or archived snapshot before citing.

## 4. Manual Methodology, Commands & Limitations

Inspect how a website signals crawler boundaries locally or on authorized/documentation domains (`External network request` only when targeting live public sites; local fixture check shown here as `Local processing`):

```bash
# Label: Local processing | Read-only (testing against synthetic fixture)
cat 03-advanced-search-and-discovery/labs/lab-03-01-advanced-search-query-construction/fixtures/robots-sample.txt
```
Notice how `robots.txt` is **voluntary** (RFC 9309)—it tells search engines not to index `/admin-drafts/` or `/internal-exports/`, yet any analyst reading `/robots.txt` sees those exact path names! Never treat `robots.txt` as security access control.

## 5. Common Mistakes, Ethical Boundaries & Knowledge Check

- **Mistake**: Assuming a search engine returns *all* matching pages. Engines cap paginated results (often ~200–400 results per query) and omit near-duplicates unless `"omit similar results"` is bypassed.
- **Ethics**: Respect site terms and `robots.txt` constraints when running automated crawls; never exploit exposed paths found via search (`ETHICS.md`).
- **GOSI Alignment**: `GOSI-OBJ-03` (Understand how search engines collect, index, and retrieve data).
- **Questions**:
  1. Why does `"word1 word2"` require positional offsets inside an inverted index?
  2. Give three technical reasons a publicly reachable webpage might not appear in a `site:` query.
- **References**:
  1. Google Search Central — How Search Works (<https://developers.google.com/search/docs/fundamentals/how-search-works>, accessed 2026-12-16; CC BY 4.0).
  2. RFC 9309: Robots Exclusion Protocol (<https://www.rfc-editor.org/rfc/rfc9309>, accessed 2026-12-16; IETF Trust).

**Next Lesson**: [`03-02`: Crawling, Indexing, and Ranking](03-02-crawling-indexing-and-ranking.md)
