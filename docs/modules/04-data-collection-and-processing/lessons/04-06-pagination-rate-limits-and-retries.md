# Lesson 04-06: Pagination, Rate Limits, and Retries

- **Lesson ID**: `04-06`
- **Estimated Study Duration**: 115 minutes
- **Prerequisites**: [`04-05`](04-05-rest-apis-and-authentication.md)

## 1. Why Naive `for page in range(1, 10)` Loops Drop Evidence

APIs split large responses across pages. Using naive fixed loops either stops early (missing critical records) or hammers endpoints until your IP is banned with `HTTP 429`. Production OSINT collectors implement deterministic **cursor/offset pagination**, **proactive rate throttling**, **`Retry-After` honoring**, and **bounded exponential backoff with jitter**.

## 2. Internal Working Principles

### A. Pagination Strategies
| Type | Example Query | Pros & Pitfalls |
|---|---|---|
| **Offset / Page** | `?page=3&per_page=50` or `?offset=100` | Simple, but if new records insert mid-scrape, Page 3 shifts and causes **duplicates or skipped rows** |
| **Cursor / Keyset** | `?cursor=eyJpZCI6MTAwfQ` or `Link: <...>; rel="next"` | Opaque/keyset bookmark; immune to mid-crawl insertions—**stop only when `next_cursor` is null/empty** |

### B. Rate Limiting, `Retry-After` & Exponential Backoff
- **Client-side Pacing**: Enforce `min_interval_sec = 1.0 / requests_per_second` *before* sending each request.
- **Handling `429` and `503`**: Check the `Retry-After` header (integer seconds or HTTP-date). If absent, compute `delay = min(max_backoff, base * (2 ** attempt) + random_jitter)`.
- **Never Retry Non-Idempotent or Permanent Errors**: Do **not** blindly retry `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, or `404 Not Found`—retrying `401`/`403` locks out accounts and wastes quotas!
- **Mandatory Timeouts**: Always pass explicit connect/read timeouts (e.g., `timeout=10.0`) so stalled sockets never hang pipelines indefinitely.

```mermaid
flowchart TD
    REQ["Prepare Page Request (Cursor + Rate-Limit Sleep)"] --> SEND["Send HTTP GET (timeout=10s)"]
    SEND --> ST{"Status Code?"}
    ST -- "200 OK" --> SAVE["Save Raw Page + Update Cursor"]
    SAVE --> MORE{"next_cursor present?"}
    MORE -- Yes --> REQ
    MORE -- No --> DONE["Collection Complete"]
    ST -- "429 / 503" --> WAIT["Honor Retry-After or Exponential Backoff + Jitter"]
    WAIT --> RETRY{"Attempts < Max?"}
    RETRY -- Yes --> SEND
    RETRY -- No --> FAIL["Log Error & Checkpoint Partial Progress"]
    ST -- "400 / 401 / 403 / 404" --> FAIL
```
*Caption: Resilient Cursor Pagination, Rate-Limit, and Backoff State Machine (original diagram).*

## 3. Practical Commands (`Local processing`)

Run OSINT-ATLAS's resilient API collector (`osint-collect`, `tools/osint_atlas/api_collector.py`) with `--dry-run` or against `LAB-04-03`'s local rate-limited API:

```bash
# Label: Local processing | Read-only (dry-run preview)
.venv/bin/osint-collect --url http://127.0.0.1:8782/api/v1/records --dry-run
```

## 4. Practical Lab, Knowledge Check & References

Complete [`LAB-04-03`: API Collection Pipeline](../labs/lab-04-03-api-collection-pipeline/README.md).
1. Why can offset pagination skip or duplicate items on a live updating feed whereas cursor pagination avoids that flaw?
2. Which HTTP status codes should trigger backoff retries (`429`, `503`, `502`), and which should stop immediately (`401`, `403`, `404`)?
- **References**:
  1. RFC 9110 (`Retry-After` & `429` / `503` semantics) (<https://www.rfc-editor.org/rfc/rfc9110>, accessed 2026-12-17).

**Next Lesson**: [`04-07`: Web Scraping Methodology](04-07-web-scraping-methodology.md)
