# Lesson 03-13: Professional Search Investigation Workflow

- **Lesson ID**: `03-13`
- **Estimated Study Duration**: 90 minutes
- **Prerequisites**: [`03-01`](03-01-search-engine-architecture.md)–[`03-12`](03-12-search-result-validation.md)

## 1. Putting Search, Archives, Multilingual Pivots & Validation Together

Professional OSINT search is a disciplined loop connecting **Module 01** (PIRs & source grading), **Module 02** (OPSEC compartments & non-attributable browsers), and **Module 03** (multi-engine queries, CDX/WARC archives, RSS, and circular-reporting defense).

## 2. End-to-End Search Workflow

```mermaid
flowchart TD
    A["1. Define PIR & OPSEC Tier (Module 01/02)"] --> B["2. Construct Engine-Specific Boolean Queries (osint-query)"]
    B --> C["3. Execute Across Independent Indexes (Google + Bing + Brave)"]
    C --> D["4. Query Direct Registries, Sitemaps & Multilingual Terms"]
    D --> E["5. Reconstruct History (Wayback CDX / Common Crawl / WARC)"]
    E --> F["6. Normalize URLs, Preserve Snapshots & Build Citations (osint-url / osint-cite)"]
    F --> G["7. Validate Independence & Refute Alternatives Before Reporting"]
```
*Caption: End-to-End Professional Search and Discovery Workflow (original diagram).*

## 3. Search Strategy Selection Matrix

| Investigative Need | Primary Channel | Supporting Tooling |
|---|---|---|
| Locate public corporate PDFs/spreadsheets | Multi-engine `site:` + `filetype:` + native portal | `osint-query`, `osint-meta`, `curl` |
| Verify whether a webpage changed or was deleted | Wayback CDX + Common Crawl CDXJ + WARC | `osint-archive`, `ArchiveBox` |
| Research foreign-jurisdiction entity | Local statutory terminology + native script + `.tld` | `osint-cite`, offline/verified translation check |
| Track ongoing regulatory bulletins | Official RSS / Atom feeds | `osint-rss`, `osint-url` |
| Measure overlap / missed domains across engines | Cross-engine SERP comparison | `osint-search-compare` |

## 4. Common Mistakes & Lessons Learned

- **Forgetting to log exact queries**: When returning to a case weeks later—or handing off to peer review—recording *exact* Boolean strings, UTC timestamps, engine used, and region settings inside `01-collection-log.md` allows teammates to reproduce or explain why results changed.

## 5. Knowledge Check & Certification Alignment

- **GOSI Alignment**: `GOSI-OBJ-03`, `GOSI-OBJ-01`, `SEC497-S2-01`, `SEC497-S2-06`.
- **Questions**:
  1. List the steps from PIR definition to final citation validation when a critical corporate webpage appears to have been deleted.
  2. Why must exact search query strings and engine settings be logged alongside retrieved URLs?
- **References**:
  1. Berkeley Protocol on Digital Open Source Investigations (<https://www.ohchr.org/en/publications/policy-and-methodological-publications/berkeley-protocol-digital-open-source>, accessed 2026-12-16).

**Next Module**: Module 04: Data Collection and Processing (scheduled Phase 3).
