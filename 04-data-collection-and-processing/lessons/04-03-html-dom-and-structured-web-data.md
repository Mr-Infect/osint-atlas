# Lesson 04-03: HTML, DOM, and Structured Web Data

- **Lesson ID**: `04-03`
- **Estimated Study Duration**: 120 minutes
- **Prerequisites**: [`04-02`](04-02-http-https-and-web-communication.md)

## 1. Why HTML Parsing Beats Regular Expressions on Markup

Beginners often try extracting links or table rows from HTML using regular expressions (`<a href="(.*?)">`). Broken quotes, nested `<div>` tags, HTML comments, and multiline attributes quickly break regexes. Instead, HTML parsers construct a **Document Object Model (DOM) tree**—allowing reliable structural queries via **CSS selectors** and **XPath**, plus extraction of hidden structured metadata (`JSON-LD`, OpenGraph `<meta>` tags).

## 2. Internal Working Principles: DOM Trees, CSS Selectors & XPath

```mermaid
flowchart TD
    HTML["Raw HTML Bytes (UTF-8)"] --> PARSE["HTML5 / lxml Parser -> DOM Tree"]
    PARSE --> CSS["CSS Selectors (table.filings tr td.entity)"]
    PARSE --> XP["XPath (//tr[td[@class='status']='Active']/td[1]/text())"]
    PARSE --> LD["Embedded Metadata (<script type='application/ld+json'> / <meta property='og:*'>)"]
```
*Caption: Structural HTML Extraction via DOM Trees, CSS, XPath, and Embedded JSON-LD (original diagram).*

- **CSS Selectors**: Fast, readable (`table#registry tbody tr`, `a[href$=".pdf"]`). Ideal for class/ID/attribute targeting in `BeautifulSoup.select()` and `Playwright`.
- **XPath 1.0 (`lxml.html`)**: More expressive than CSS—supports **parent/sibling axes** (`../`, `following-sibling::`) and **text-content matching** (`//th[contains(text(),'Registration ID')]/following-sibling::td[1]`), making it resilient when CSS class names are auto-generated hashes (`class="x9a2f"`).
- **Embedded Structured Data (`<script type="application/ld+json">`)**: Many websites embed clean Schema.org JSON-LD blocks inside HTML for SEO—providing exact organization names, addresses, and publication dates without fragile CSS scraping!

## 3. Static vs. Dynamically Rendered DOM
When inspecting a webpage in DevTools, **Elements** shows the **live post-JavaScript DOM**, whereas **View Page Source (`Ctrl+U`)** or `curl` shows the **initial server HTML**. Always check `View Page Source` before writing a `BeautifulSoup` script—if the table rows aren't in initial HTML, look in DevTools **Network → Fetch/XHR** for the underlying JSON API!

## 4. Practical Commands & Extraction (`Local processing` | `Read-only`)

Extract structured records cleanly from local HTML using OSINT-ATLAS's stdlib-compatible extractor (`osint-extract`, `tools/osint_atlas/structured_extractor.py`):

```bash
# Label: Local processing | Read-only
.venv/bin/osint-extract html 04-data-collection-and-processing/labs/lab-04-02-structured-data-extraction/fixtures/registry-page.html --json
```

## 5. Common Mistakes, Limitations & Knowledge Check

- **Mistake**: Scraping volatile auto-generated CSS classes (`div.css-1a2b3c`) instead of semantic attributes (`[data-entity-id]`, `aria-label`, `<th>` label text via XPath, or JSON-LD).
- **Practical Lab**: Complete [`LAB-04-02`](../labs/lab-04-02-structured-data-extraction/README.md).
- **GOSI Alignment**: `GOSI-OBJ-03`, `SEC497-S2-02`.
- **Questions**:
  1. Why can DevTools' Elements panel show table rows that `curl` and `BeautifulSoup` cannot see in initial HTML?
  2. When does XPath outperform CSS selectors for HTML extraction?
- **References**:
  1. Beautiful Soup 4 Docs (<https://www.crummy.com/software/BeautifulSoup/bs4/doc/>, accessed 2026-12-17).
  2. lxml Documentation (<https://lxml.de/>, accessed 2026-12-17).

**Next Lesson**: [`04-04`: JSON, XML, CSV, and Data Formats](04-04-json-xml-csv-and-data-formats.md)
