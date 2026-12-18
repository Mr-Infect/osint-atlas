# Lesson 03-05: Search Engine Comparison

- **Lesson ID**: `03-05`
- **Estimated Study Duration**: 105 minutes
- **Prerequisites**: [`03-04`](03-04-boolean-query-construction.md)

## 1. Why Single-Engine Searching Creates Blind Spots

No single search engine indexes the entire public web, and different engines apply vastly different crawling schedules, ranking weights, legal/DMCA takedowns, and operator rules. Relying solely on Google—or solely on DuckDuckGo—guarantees missing critical public records.

## 2. Comparative Architecture of Major Engines

| Search Engine | Primary Index Source | Key Strengths for OSINT | Key Limitations & Quirks |
|---|---|---|---|
| **Google Search** | Independent proprietary Googlebot index | Largest overall web & PDF corpus; supports `before:` / `after:`, strong `site:` & `filetype:` | Aggressive personalization/geo-bias; `cache:` (2024) & `link:` (2017) retired; frequent CAPTCHAs over Tor/VPN |
| **Microsoft Bing** | Independent proprietary Bingbot index | Distinct crawl coverage; surfaces pages removed or down-ranked by Google; `contains:`/`inbody:` support | Sometimes aggregates/weights commercial portals heavily; narrower historical date operator parity |
| **DuckDuckGo** | Syndicated primarily from Bing + own crawlers + instant answers | Minimal tracking/personalization by default; `!bang` shortcuts (`!w`, `!gh`, `!wayback`); works cleanly in privacy browsers | Shares Bing's core web index blind spots—comparing DDG vs. Bing often overlaps heavily! |
| **Brave Search** | Independent Brave Web Discovery Project index | Truly independent index (reduced Bing/Google overlap); clean `ext:`, `intitle:`, `site:`, `AND`/`OR`/`NOT` operators; strong privacy posture | Smaller long-tail PDF/archive depth than Google on obscure regional sub-domains |

### Understanding Index Overlap vs. Independence
A crucial insight for investigators: **DuckDuckGo largely draws web results from Bing's index**, meaning querying Bing + DuckDuckGo provides far less *index diversity* than querying **Google + Bing + Brave Search** (three independent indexes!).

## 3. Practical Result Comparison (`Local processing` | `Read-only`)

Use OSINT-ATLAS's `osint-search-compare` (`tools/osint_atlas/search_comparator.py`) to compare exported/synthetic search result sets across engines, normalize URLs, compute **Jaccard overlap**, and highlight **unique domain/URL discoveries** missed by a single engine:

```bash
# Label: Local processing | Read-only
.venv/bin/osint-search-compare \
  03-advanced-search-and-discovery/labs/lab-03-02-search-engine-result-comparison/fixtures/serp-google.json \
  03-advanced-search-and-discovery/labs/lab-03-02-search-engine-result-comparison/fixtures/serp-bing.json \
  03-advanced-search-and-discovery/labs/lab-03-02-search-engine-result-comparison/fixtures/serp-brave.json
```

## 4. Common Mistakes, Limitations & Knowledge Check

- **Mistake**: Running the identical Google query syntax blindly in Brave or DuckDuckGo without checking whether `before:`/`after:` or `filetype:` syntax differs (e.g., Brave recommends `ext:`/`filetype:` and uppercase `AND`/`OR`/`NOT`).
- **Practical Lab**: Complete [`LAB-03-02`](../labs/lab-03-02-search-engine-result-comparison/README.md).
- **GOSI Alignment**: `GOSI-OBJ-03`, `SEC497-S2-01`.
- **Questions**:
  1. Why does querying Google + Brave provide better index diversity than querying Bing + DuckDuckGo?
  2. What metric (`|A ∩ B| / |A ∪ B|`) measures overlap between two search result sets?
- **References**:
  1. Brave Search Documentation (<https://api.search.brave.com/app/documentation/web-search/search-operators>, accessed 2026-12-16).
  2. DuckDuckGo Bangs & Help (<https://duckduckgo.com/bang>, accessed 2026-12-16).

**Next Lesson**: [`03-06`: Document and Public Record Discovery](03-06-document-and-public-record-discovery.md)
