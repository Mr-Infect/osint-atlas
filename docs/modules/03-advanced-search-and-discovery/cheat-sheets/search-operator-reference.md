# Comprehensive Search Operator Reference

**Last Verified**: `2026-12-16`  
**Scope Note**: All examples target benign public documentation or RFC 2606 training domains (`example.org`). Operators change frequently; deprecated operators are explicitly labeled so analysts do not rely on broken syntax.

## 1. Active & Widely Supported Operators

| Operator | Engines Supporting | Syntax | Purpose | Benign Example | Expected Behavior | Key Limitations | Verified |
|---|---|---|---|---|---|---|---|
| `site:` | Google, Bing, DDG, Brave | `site:domain.example` | Restrict results to exact host, domain, or subpath | `site:rfc-editor.org "robots exclusion"` | Returns indexed pages under `rfc-editor.org` matching phrase | Subdomain coverage varies; engines cap total displayed results (~300–400) | 2026-12-16 |
| `filetype:` / `ext:` | Google, Bing, DDG, Brave (`ext:`) | `filetype:pdf` | Filter indexed documents by file format | `site:nist.gov filetype:pdf "incident response"` | Surfaces PDF publications hosted on `nist.gov` | Only finds files crawlers fetched and parsed; password-protected/scanned PDFs without OCR may miss text matches | 2026-12-16 |
| `intitle:` | Google, Bing, DDG, Brave | `intitle:"annual report"` | Match term/phrase inside HTML `<title>` | `site:example.org intitle:"domain"` | Narrows noisy body hits to pages titled with keyword | Matches only `<title>` text; ignores JavaScript-rendered late title mutations if crawler skipped JS | 2026-12-16 |
| `inurl:` | Google, Bing (`inbody:`/`url`), DDG | `inurl:press-release` | Match token in URL path or slug | `site:ietf.org inurl:rfc9309` | Finds URLs containing substring `rfc9309` | Substring matching differs across engines; Brave prioritizes `site:`/`intitle:`/`ext:` | 2026-12-16 |
| `before:` | Google | `before:YYYY-MM-DD` | Filter pages indexed/dated before cutoff | `site:ietf.org "robots" before:2023-01-01` | Filters by Google's estimated page publication/update date | Date estimation can misclassify pages whose footer copyright updates annually | 2026-12-16 |
| `after:` | Google | `after:YYYY-MM-DD` | Filter pages indexed/dated after cutoff | `site:ietf.org "CDX" after:2022-01-01` | Surfaces newer publications after threshold | Same date-estimation heuristic limits as `before:` | 2026-12-16 |
| `"..."` (Exact Phrase) | Google, Bing, DDG, Brave | `"exact multi word phrase"` | Match exact adjacent token sequence | `"Berkeley Protocol on Digital Open Source"` | Suppresses broad synonym expansion | Punctuation inside quotes is usually normalized/ignored; overly long phrases drop results | 2026-12-16 |
| `-` (Exclusion) | Google, Bing, DDG | `-unwanted` or `-site:x` | Remove results containing noise term or domain | `"open source intelligence" -course -sale` | Excludes commercial ad noise | No space allowed after `-` (`- term` fails as subtraction!); excessive exclusions break query budgets | 2026-12-16 |
| `OR` / `\|` | Google, Bing, DDG, Brave | `(termA OR termB)` | Match either variant (e.g., spelling/acronym) | `site:example.org ("annual report" OR "10-K")` | Broadens recall across synonyms | Must be uppercase `OR`; pair with parentheses when combining with `site:` | 2026-12-16 |

## 2. Deprecated, Retired, or Unreliable Operators (DO NOT RELY ON)

| Operator | Historical Purpose | Current Status (Verified 2026-12-16) | Recommended Replacement |
|---|---|---|---|
| `cache:` (Google) | View Google's last crawled snapshot of a URL | **Retired / Deprecated (Sept 2024)** — Google removed cached links & disabled `cache:` operator | Internet Archive Wayback Machine (`web.archive.org`) or Common Crawl CDX |
| `link:` (Google) | Find pages linking to a URL | **Deprecated (2017)** — returns incomplete/non-functional data | Mention search (`"target.example" -site:target.example`) or dedicated backlink indexes |
| `+` (Google literal match) | Force exact word inclusion | **Deprecated** (replaced by `"..."` quotes) | Wrap exact token in quotes `"word"` |
| `info:` (Google) | Show page summary & related links | **Deprecated** | Inspect URL directly or via Wayback CDX / "About this result" |
| `inanchor:` / `allinanchor:` | Match link anchor text | **Unreliable / Deprecated in many contexts** | Combine `intitle:` + exact phrase + `-site:` |
