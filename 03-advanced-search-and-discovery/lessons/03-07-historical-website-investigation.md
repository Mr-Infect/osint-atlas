# Lesson 03-07: Historical Website Investigation

- **Lesson ID**: `03-07`
- **Estimated Study Duration**: 120 minutes
- **Prerequisites**: [`03-06`](03-06-document-and-public-record-discovery.md)

## 1. Why Historical Web Reconstruction Matters

Live websites are ephemeral: companies quietly rewrite leadership biographies, scrub past claims, alter privacy policies, or abandon domains entirely—while threat actors repurpose expired domains. Because Google retired its `cache:` operator in September 2024, historical website investigation now centers on **external web archives** (Wayback Machine, Common Crawl, national web archives) and **local archival preservation** (ArchiveBox, WARC).

## 2. Internal Working Principles: Capture Timestamps, Rewrites & Gaps

When an archive crawler snapshots `https://northstar-group.example/leadership.html`:
- It records the exact UTC capture timestamp (`YYYYMMDDhhmmss`, e.g., `20240512143022`), HTTP status (`200`, `301`, `404`), MIME type, and payload SHA-1/SHA-256 digest.
- **Dynamic vs. Static Mismatch**: Older captures often saved HTML while missing external CSS, images, or JavaScript-injected API JSON—causing a rendered Wayback page to look broken or display *modern* embedded widgets unless viewed via raw source (`id_` flag in Wayback URLs, e.g., `.../web/20240512143022id_/https://...`).
- **Selective Absence & Takedowns**: Archives exclude sites blocked by historical `robots.txt` rules (in some periods) or removed via verified owner exclusion requests. Missing snapshots never prove a site did not exist!

```mermaid
flowchart LR
    Q["Target Domain / URL"] --> CDX["Query CDX Index (Timestamps + HTTP Status + Digest)"]
    CDX --> DEDUP["Filter HTTP 200 & Distinct Content Digests"]
    DEDUP --> DIFF["Compare Raw HTML Across T1 -> T2 -> T3"]
    DIFF --> COR["Corroborate with External Mentions / CT Logs / Filings"]
```
*Caption: Reproducible Historical Website Reconstruction Pipeline (original diagram).*

## 3. Manual Investigation Methodology

1. **Enumerate Captures via CDX First**: Before clicking random calendar bubbles in a browser, query the CDX metadata index to list every capture timestamp, HTTP status code, and **content digest**! Whenever two captures share the exact same digest, the page did not change—jump straight to timestamps where `digest` changed!
2. **Track Redirect & Ownership Transitions**: A change from `200 OK` → `404` → `301` → `200` with a totally different `<title>` or language often marks a **domain expiration and re-registration** (critical for avoiding false attribution across time!).
3. **Preserve Diffs Locally**: Save raw HTML/text versions from `T1` and `T2`, hash both (`osint-hash`), and compute a line diff (`diff -u`).

## 4. Practical Commands (`Local processing` | `Read-only`)

Parse a CDX/CDXJ snapshot fixture using OSINT-ATLAS's `osint-archive` (`tools/osint_atlas/archive_parser.py`) to inspect status transitions and distinct content digests:

```bash
# Label: Local processing | Read-only
.venv/bin/osint-archive cdx 03-advanced-search-and-discovery/labs/lab-03-03-historical-website-reconstruction/fixtures/wayback-cdx.json
```

## 5. Common Mistakes, Limitations & Knowledge Check

- **Mistake 1**: Attributing 2026 content on a domain to a 2022 registrant (or vice versa) without checking archive digests and WHOIS/RDAP transitions for domain drop/re-registration.
- **Mistake 2**: Citing a broken Wayback UI screenshot without inspecting raw archived HTML (`id_` modifier or WARC record).
- **Practical Lab**: Complete [`LAB-03-03`](../labs/lab-03-03-historical-website-reconstruction/README.md).
- **GOSI Alignment**: `GOSI-OBJ-03`, `GOSI-OBJ-01`, `SEC497-S2-01`.
- **Questions**:
  1. How does comparing content digests in a CDX index speed up multi-year historical page analysis?
  2. Why can a sudden `200 -> 404 -> 301` sequence across years warn against attributing old content to current domain owners?
- **References**:
  1. pywb CDX Server API (<https://github.com/webrecorder/pywb/wiki/CDX-Server-API>, accessed 2026-12-16).

**Next Lesson**: [`03-08`: Web Archives and Common Crawl](03-08-web-archives-and-common-crawl.md)
