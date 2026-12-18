# Lesson 03-12: Search Result Validation

- **Lesson ID**: `03-12`
- **Estimated Study Duration**: 120 minutes
- **Prerequisites**: [`03-11`](03-11-search-monitoring-and-rss.md)

## 1. The Core Rule: Discovery Is NOT Verification

Search engines rank **relevance and popularity**, not truth. SEO spam sites, AI-generated content farms, typosquatted lookalike domains, stale cached pages, and circular press-release syndication routinely climb to Page 1 of search results. Every discovered URL must pass structured validation before entering an intelligence assessment.

## 2. Five Validation Checks for Every Search Result

1. **Origin & Domain Authenticity**: Inspect the exact domain (`osint-url` + Module 08 DNS/RDAP/TLS). Does `northwind-notice.example` actually belong to the municipality, or is it a newly registered lookalike mimicking `northwind.gov.example`?
2. **Freshness & Temporal Accuracy**: Does the page's claimed event date match its HTTP `Last-Modified`, PDF `/CreationDate`, archive first-seen timestamp, and internal text? Never rely solely on Google's SERP snippet date!
3. **Primary vs. Secondary Provenance**: Does the article link to an underlying primary filing/PDF/dataset, or does it merely paraphrase another blog?
4. **Source Independence (Defeating Circular Reporting)**: Map citation chains (`osint-cite`). Five news portals reprinting the exact same syndicated wire release (`"Source: PRWire-101"`) count as **one** single-origin claim (`1x`), not five independent confirmations (`5x`)!
5. **Contradiction & Negative Search**: Actively search for refutations (`"Northwind Civic Transit" (correction OR retraction OR hoax OR "not affiliated")`) to counter confirmation bias.

```mermaid
flowchart TD
    HIT["Search Result Discovered"] --> V1{"1. Authentic Official Origin?"}
    V1 -- No / Unknown --> V2["Grade Source Lower & Check Primary Registry"]
    V1 -- Yes --> V3{"2. Timestamp & Stale-Result Check Passed?"}
    V3 -- No --> STALE["Flag Stale / Expired Domain / Outdated Snippet"]
    V3 -- Yes --> V4{"3. Independent of Earlier Cited Sources?"}
    V4 -- No --> CIRC["Flag Circular Reporting (Count as 1 Origin!)"]
    V4 -- Yes --> ACC["Accept with Admiralty Grade + SHA-256 Citation"]
```
*Caption: Five-Gate Search Result Validation Protocol (original diagram).*

## 3. Practical Commands (`Local processing` | `Read-only`)

Build a provenance citation ledger and detect duplicate/circular origins across collected search evidence using `osint-cite` (`tools/osint_atlas/source_citation.py`):

```bash
# Label: Local processing | Read-only
.venv/bin/osint-cite 03-advanced-search-and-discovery/labs/lab-03-06-research-pivoting-and-circular-reporting/fixtures/citations.json
```

## 4. Common Mistakes, Ethical Boundaries & Knowledge Check

- **Mistake**: Citing a search engine snippet URL directly (e.g., `google.com/url?q=...`) instead of the canonical normalized target URL and preserved capture hash.
- **Practical Lab**: Complete [`LAB-03-06`](../labs/lab-03-06-research-pivoting-and-circular-reporting/README.md).
- **GOSI Alignment**: `GOSI-OBJ-03`, `GOSI-OBJ-01`.
- **Questions**:
  1. Why can five search results on five different news domains still represent only a single primary origin?
  2. Why should you run explicit negative/retraction queries after finding a compelling match?
- **References**:
  1. ICD 203: Analytic Standards (<https://www.dni.gov/files/documents/ICD/ICD_203_Analytic_Standards.pdf>, accessed 2026-12-16).

**Next Lesson**: [`03-13`: Professional Search Investigation Workflow](03-13-professional-search-investigation-workflow.md)
