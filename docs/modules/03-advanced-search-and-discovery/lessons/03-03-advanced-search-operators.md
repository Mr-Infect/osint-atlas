# Lesson 03-03: Advanced Search Operators

- **Lesson ID**: `03-03`
- **Estimated Study Duration**: 120 minutes
- **Prerequisites**: [`03-02`](03-02-crawling-indexing-and-ranking.md)

## 1. What Search Operators Are and Why Precision Beats Volume

Typing broad keywords into a search bar yields millions of SEO-optimized blogs. **Advanced search operators** (`site:`, `filetype:`, `intitle:`, `inurl:`, `before:`, `after:`, `"..."`, `-`) constrain the inverted index query to exact domains, file formats, metadata fields, and time windows—turning noisy SERPs into targeted investigative discovery.

## 2. Internal Working Principles & Operator Mechanics

| Operator | Indexed Field Queried | Critical Rules & Edge Cases |
|---|---|---|
| `site:` | Hostname / domain suffix / path prefix | No space after colon (`site:example.org`, never `site: example.org`). Combine with `-site:www.example.org` to uncover forgotten subdomains! |
| `filetype:` / `ext:` | Detected MIME / URL extension | `filetype:pdf`, `csv`, `xlsx`, `docx`, `xml`, `json`. Brave Search documents `ext:` and `filetype:`. |
| `intitle:` | `<title>` HTML tag / PDF document title | Use quotes for phrases: `intitle:"board of directors"`. |
| `inurl:` | Normalized URL path tokens | Finds structural endpoints like `inurl:press-release` or `inurl:procurement`. |
| `before:` / `after:` | Search engine's estimated pub/update date | Supported by Google (`YYYY-MM-DD` or `YYYY`); date estimates can drift if dynamic footers update annually. |
| `"..."` | Adjacent positional token list | Suppresses stemming/synonym expansion (`"Meridian BioSupply"`), though punctuation inside quotes is still normalized away. |
| `-` | Inverted exclusion filter | No space after hyphen (`-course`). Never place `-` inside quotes. |

### Deprecated Operators You Must Know
- **Google `cache:`**: Officially **retired in September 2024**. Replace with Wayback Machine (`web.archive.org`) or Common Crawl.
- **Google `link:`**: Deprecated since **2017**; replace with mention queries (`"target.example" -site:target.example`).

## 3. Systematic Operator Refinement Workflow (Funnel Method)

Start broad to observe noise, then iteratively layer operators:
1. **Baseline**: `"Harborlight Logistics"` → 45,000 results (includes unrelated shipping blogs).
2. **Exclude noise**: `"Harborlight Logistics" -freight-quote -careers` → removes job boards & ads.
3. **Target primary documents**: `"Harborlight Logistics" (filetype:pdf OR filetype:csv)` → surfaces regulatory filings and public reports.
4. **Pivot off target site**: `"Harborlight Logistics" -site:harborlight.example` → finds external mentions, news, and vendor directories.

## 4. Local Query Construction Helper (`Local processing`)

Use OSINT-ATLAS's `osint-query` (`tools/osint_atlas/search_query_builder.py`) to build syntactically valid, engine-specific queries with deprecated-operator warnings:

```bash
# Label: Local processing | Read-only
.venv/bin/osint-query --engine google --site example.org --filetype pdf --intitle "annual report" --after 2024-01-01 --terms "compliance audit"
```
Output:
```text
[google] site:example.org filetype:pdf intitle:"annual report" after:2024-01-01 "compliance audit"
```

## 5. Limitations, Common Mistakes & Ethical Boundaries

- **Mistake 1**: Putting spaces after colons (`site: example.org`) or hyphens (`- pdf`), which breaks operator parsing.
- **Mistake 2**: Expecting `filetype:pdf` to search inside scanned image-only PDFs lacking an OCR text layer.
- **Ethics**: Never build or deploy automated operator lists ("dorks") aimed at discovering exposed private credentials, misconfigured private health records, or unauthorized admin backdoors (`ETHICS.md`).

## 6. Knowledge Check & References

- **GOSI Alignment**: `GOSI-OBJ-03`, `SEC497-S2-01`.
- **Full Reference Table**: [`cheat-sheets/search-operator-reference.md`](../cheat-sheets/search-operator-reference.md).
- **Questions**:
  1. Why is `site:example.org -site:www.example.org` a classic subdomain-discovery search pattern?
  2. Which two once-famous Google operators (`cache:` and `link:`) are retired and must be replaced with web archives or mention searches?
- **References**:
  1. Google Search Central Operators (<https://developers.google.com/search/docs/monitor-debug/search-operators/all-search-site>, accessed 2026-12-16).
  2. Brave Search Operators (<https://api.search.brave.com/app/documentation/web-search/search-operators>, accessed 2026-12-16).

**Next Lesson**: [`03-04`: Boolean Query Construction](03-04-boolean-query-construction.md)
