# Lesson 04-07: Web Scraping Methodology

- **Lesson ID**: `04-07`
- **Estimated Study Duration**: 110 minutes
- **Prerequisites**: [`04-06`](04-06-pagination-rate-limits-and-retries.md)

## 1. Disciplined Scraping vs. Blind Harvesting

Web scraping extracts structured records from public HTML when no API, RSS feed, or bulk download exists. Professional scraping prioritizes **politeness, scope discipline, raw preservation, and structural resilience**—never brute-force speed or evasion.

## 2. Five-Step Scraping Methodology

1. **Pre-Flight Check**: Check `/robots.txt`, site Terms of Service, and whether an API/CSV/RSS already provides the data cleanly.
2. **Scope & Depth Boundaries**: Define exact allowed domains/paths (`allowed_domains`) and max depth; never let a recursive crawler wander across external hyperlinks!
3. **Polite Identity & Throttling**: Set a clear, honest descriptive `User-Agent` (unless an authorized tier-2 OPSEC profile is required) and apply >= `1–2s` delays (`DOWNLOAD_DELAY` / `CONCURRENT_REQUESTS_PER_DOMAIN = 1` in **Scrapy**). **Never** implement CAPTCHA bypass, WAF evasion, or rotating residential proxy abuse (`ETHICS.md`).
4. **Save Raw HTML Before Parsing**: Store raw HTML/WARC with UTC timestamp + SHA-256 so selector fixes never require re-scraping.
5. **Defensive Selector Design**: Prefer semantic attributes (`id`, `data-*`, JSON-LD, table headers via XPath) over fragile positional CSS (`div > div:nth-child(4)`), and log empty/null extractions immediately.

## 3. Tool Selection: `BeautifulSoup` vs. `lxml` vs. `Scrapy`

| Tool | Best Fit | Memory & Speed |
|---|---|---|
| **`BeautifulSoup` (`bs4`)** | Small-to-medium single-page HTML parsing; forgiving on broken HTML | Easy API (`select()`), slower in pure Python |
| **`lxml`** | High-speed C-backed (`libxml2`) XML/HTML parsing and full **XPath 1.0** queries | Very fast, low memory overhead |
| **`Scrapy`** | Multi-page structured crawl pipelines with built-in throttling, `robots.txt` (`ROBOTSTXT_OBEY = True`), retries, and JSONL item feeds | Steeper learning curve; asynchronous Twisted engine |

## 4. Common Mistakes, Ethical Boundaries & Knowledge Check

- **Mistake**: Failing to check `ROBOTSTXT_OBEY` or omitting link domain allowlists (`allowed_domains`), causing crawlers to hammer unintended external hosts.
- **GOSI Alignment**: `GOSI-OBJ-03`, `SEC497-S2-02`.
- **Questions**:
  1. Why should Scrapy projects keep `ROBOTSTXT_OBEY = True` and `CONCURRENT_REQUESTS_PER_DOMAIN` conservative by default?
  2. Why should raw HTML pages be archived locally *before* applying BeautifulSoup extraction logic?
- **References**:
  1. Scrapy Documentation (<https://docs.scrapy.org/>, accessed 2026-12-17; BSD 3-Clause).
  2. Beautiful Soup 4 (<https://www.crummy.com/software/BeautifulSoup/bs4/doc/>, accessed 2026-12-17).

**Next Lesson**: [`04-08`: Browser Automation and Dynamic Content](04-08-browser-automation-and-dynamic-content.md)
