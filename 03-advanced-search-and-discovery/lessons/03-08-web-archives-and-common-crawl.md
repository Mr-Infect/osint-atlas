# Lesson 03-08: Web Archives and Common Crawl

- **Lesson ID**: `03-08`
- **Estimated Study Duration**: 120 minutes
- **Prerequisites**: [`03-07`](03-07-historical-website-investigation.md)

## 1. Architecture of Wayback Machine, Common Crawl & WARC Containers

Web archiving relies on open standards—primarily **SURT**, **CDX/CDXJ**, and **WARC (ISO 28500)**—allowing tools like Wayback Machine, Common Crawl, and self-hosted ArchiveBox to interoperate cleanly.

## 2. Internal Working Principles

### A. SURT (Sort-friendly URI Reordering Transform)
CDX indexes reverse domain labels so subdomains sort adjacently on disk:
- `https://sub.northstar-group.example/reports/q1.pdf` → SURT key: `example,northstar-group,sub)/reports/q1.pdf`
- Querying prefix `example,northstar-group` (`matchType=domain`) instantly locates **all historical subdomains and paths** ever crawled under `northstar-group.example`!

### B. Wayback Machine CDX API vs. Common Crawl CDXJ API
- **Wayback Machine** (<https://web.archive.org/cdx/search/cdx>): Single continuous index (1996–present) returning JSON arrays or space-delimited lines. Supports `matchType=prefix|domain`, `filter=statuscode:200`, `collapse=digest`, and `fl=timestamp,original,statuscode,digest`. Must be rate-limited gently (avoid bursts that trigger HTTP `429`).
- **Common Crawl** (<https://index.commoncrawl.org/>): Non-profit monthly web crawls (`collinfo.json` lists crawl IDs such as `CC-MAIN-2026-10`). Each record is **CDXJ** (`<surt> <timestamp> <json_metadata>`) giving the exact `filename` (WARC path on S3/HTTPS), byte `offset`, and `length`—letting you fetch **only the compressed byte range** (`Range: bytes=offset-(offset+length-1)`) for one archived page without downloading multi-terabyte crawls!

### C. ISO 28500 WARC Format
A `.warc` (or `.warc.gz`) file stores sequential self-describing records:
- `warcinfo`: Crawl software, operator, and capture metadata.
- `request`: Exact outbound HTTP request headers sent by the archiver.
- `response`: Exact inbound HTTP status line, response headers, and body bytes verbatim—making WARC vastly stronger than screenshots for evidentiary provenance!
- `metadata` / `revisit`: Deduplication pointers when identical payload digests repeat.

```mermaid
flowchart LR
    CRAWL["Common Crawl / Wayback / ArchiveBox"] --> CDXJ["CDX / CDXJ Index (SURT + Timestamp + Status + Offset/Length)"]
    CDXJ -->|"Byte-Range Fetch or Local Read"| WARC["ISO 28500 WARC Record (warcinfo + request + response)"]
    WARC --> PARSE["osint-archive warc (Extract Headers, Status, SHA-256)"]
```
*Caption: From SURT/CDXJ Index Lookup to ISO 28500 WARC Evidence Extraction (original diagram).*

## 3. Practical Commands (`Local processing` | `Read-only`)

Inspect both CDXJ index lines and an actual local `.warc` fixture using `osint-archive`:

```bash
# Label: Local processing | Read-only
.venv/bin/osint-archive warc 03-advanced-search-and-discovery/labs/lab-03-03-historical-website-reconstruction/fixtures/sample-capture.warc
```

## 4. Limitations, Common Mistakes & Knowledge Check

- **Mistake 1**: Querying only one Common Crawl `CC-MAIN-*` collection and concluding a domain was never crawled; check `collinfo.json` across relevant quarters.
- **Mistake 2**: Assuming Common Crawl covers all pages behind login forms or strict `robots.txt` disallows.
- **GOSI Alignment**: `GOSI-OBJ-03`, `GOSI-OBJ-01`.
- **Questions**:
  1. Why do CDX indexes transform `https://blog.example.org/news` into SURT key `org,example,blog)/news`?
  2. What makes a `.warc` capture stronger evidentiary provenance than a cropped PNG screenshot?
- **References**:
  1. Common Crawl Overview (<https://commoncrawl.org/overview>, accessed 2026-12-16).
  2. IIPC WARC 1.1 Specification (<https://iipc.github.io/warc-specifications/specifications/warc-format/warc-1.1/>, accessed 2026-12-16).

**Next Lesson**: [`03-09`: Multilingual Search Methodology](03-09-multilingual-search-methodology.md)
