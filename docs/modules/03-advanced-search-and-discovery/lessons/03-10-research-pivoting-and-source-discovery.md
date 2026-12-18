# Lesson 03-10: Research Pivoting and Source Discovery

- **Lesson ID**: `03-10`
- **Estimated Study Duration**: 110 minutes
- **Prerequisites**: [`03-09`](03-09-multilingual-search-methodology.md)

## 1. What Research Pivoting Is

An initial search rarely answers an entire Intelligence Requirement directly. Instead, it uncovers **selectors**—distinctive strings, registry numbers, contact addresses, legal disclaimers, analytics IDs, unique phrases, or document authors—that let an investigator **pivot** sideways into new domains, filings, and sources. **Source discovery** is the systematic habit of mapping *where authoritative data lives* for a topic rather than guessing keywords blindly.

## 2. Internal Working Principles: High-Diagnosticity vs. False-Positive Pivots

Not every shared attribute is a valid pivot! Compare pivot diagnosticity carefully:

| Observed Selector | Pivot Strength | Why? |
|---|---|---|
| Unique corporate registry ID / LEI / patent number | **High** | Legally assigned to one specific entity |
| Rare multi-sentence boilerplate legal notice / error string | **High** | Unlikely to appear identically by coincidence across unrelated sites |
| Shared CDN IP (`Cloudflare`) or generic `WordPress 6.x` theme | **Very Low** | Shared by millions of unrelated websites |
| Common personal name (`John Smith`) or generic city street | **Very Low** | High collision rate—causes false attribution |

```mermaid
flowchart LR
    S["Seed Entity (northstar-group.example)"] --> D1["Discover Selector: Registry ID REG-77410 & Legal Phrase"]
    D1 --> P1["Pivot 1: Exact-Phrase Search -site:northstar-group.example"]
    D1 --> P2["Pivot 2: Municipal Procurement PDF Portal"]
    D1 --> P3["Pivot 3: Wayback Historical Capture"]
    P1 --> EVAL{"Independent Corroboration or Shared Origin?"}
    P2 --> EVAL
    P3 --> EVAL
```
*Caption: Selector-Driven Research Pivoting and Independence Check (original diagram).*

## 3. Source Discovery Taxonomy
When entering an unfamiliar domain (maritime, aviation, municipal procurement, academic research, or open-source software), map sources in four tiers before searching:
1. **Official Primary Registries** (e.g., government open-data portals, court indexes, patent offices, RIRs).
2. **Domain-Specific Indexes** (e.g., OSINT Framework taxonomy <https://osintframework.com/>, GitHub, PyPI/npm, OpenCorporates/national registries).
3. **Structured Syndication & Archives** (RSS/Atom, Wayback CDX, Common Crawl).
4. **General Web Search Engines** (Google, Bing, Brave—used to locate portals and documents).

## 4. Common Mistakes, Ethical Boundaries & Knowledge Check

- **Mistake**: Pivoting blindly on a common template footer (`"Powered by Acme Theme"`) and claiming dozens of unrelated small businesses share the same owner.
- **Practical Lab**: Complete [`LAB-03-06`](../labs/lab-03-06-research-pivoting-and-circular-reporting/README.md).
- **GOSI Alignment**: `GOSI-OBJ-03`, `GOSI-OBJ-01`.
- **Questions**:
  1. Why is a unique corporate registration number a stronger pivot than a shared CDN IP address or common CMS template?
  2. Why should `-site:seed-domain.example` accompany an exact-phrase pivot?
- **References**:
  1. OSINT Framework (<https://osintframework.com/>, accessed 2026-12-16; Source taxonomy).

**Next Lesson**: [`03-11`: Search Monitoring and RSS](03-11-search-monitoring-and-rss.md)
