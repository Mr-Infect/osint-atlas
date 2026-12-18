# Lesson 04-02: HTTP, HTTPS, and Web Communication

- **Lesson ID**: `04-02`
- **Estimated Study Duration**: 135 minutes
- **Prerequisites**: [`04-01`](04-01-information-collection-architecture.md)

## 1. What HTTP/HTTPS Is and Why Protocol Literacy Matters

Every web scraper, API client, and browser runs over **HTTP** (Hypertext Transfer Protocol, **RFC 9110**) secured by **TLS** (`https://`). When a collection script fails with `406 Not Acceptable`, returns garbled bytes instead of JSON, silently follows a `302` redirect onto a login page, or stalls on stale cache headers, only analysts who understand HTTP wire mechanics can diagnose the cause without guessing.

## 2. Internal Working Principles & Architecture

### A. Request & Response Lifecycle
1. **DNS & TCP/QUIC Transport**: Client resolves hostname → opens TCP (`HTTP/1.1`, `HTTP/2`) or UDP/QUIC (`HTTP/3`) socket to port `443`.
2. **TLS Handshake**: Client sends `ClientHello` (SNI hostname + ALPN `h2`/`http/1.1` + cipher suites); Server presents X.509 certificate chain; ephemeral ECDHE keys establish encrypted session.
3. **HTTP Request**: Method (`GET`, `HEAD`, `POST`, `OPTIONS`) + Path + Query (`?page=2`) + Headers (`Host`, `Accept`, `Authorization`, `Accept-Encoding`) + optional Body.
4. **HTTP Response**: Status code (`200`, `301`, `403`, `429`, `503`) + Response Headers (`Content-Type`, `Content-Encoding`, `Cache-Control`, `ETag`, `Location`, `Retry-After`) + Payload Body.

### B. HTTP/1.1 vs. HTTP/2 vs. HTTP/3
- **HTTP/1.1**: Plaintext line-based framing; one active request per TCP connection unless pipelined (causing head-of-line blocking); requires explicit `Host:` header.
- **HTTP/2 (RFC 9113)**: Binary framing multiplexing dozens of concurrent streams over **one** TLS TCP connection with **HPACK header compression** (`curl --http2` / `httpx.Client(http2=True)`).
- **HTTP/3 (RFC 9114)**: Replaces TCP with **QUIC over UDP/443**, eliminating TCP head-of-line packet loss stalls and supporting faster connection migration.

### C. Key Status Codes, Content Negotiation, Compression & Caching
- **2xx Success**: `200 OK`, `204 No Content`, `206 Partial Content` (byte-range fetches like Common Crawl WARCs!).
- **3xx Redirects**: `301 Moved Permanently` / `308` (cacheable), `302 Found` / `307` (temporary), `304 Not Modified` (when `If-None-Match: <ETag>` matches!). **OSINT Warning**: Auto-following redirects (`-L`) can carry your request onto unexpected third-party domains or login walls!
- **4xx Client Errors**: `400 Bad Request`, `401 Unauthorized` (missing/bad auth), `403 Forbidden` (WAF/policy denial), `404 Not Found`, `406 Not Acceptable` (`Accept:` mismatch), `429 Too Many Requests` (rate limit—inspect `Retry-After`!).
- **5xx Server Errors**: `500`, `502 Bad Gateway`, `503 Service Unavailable` (transient—retry with backoff), `504 Gateway Timeout`.
- **Content Negotiation & Compression**: Sending `Accept: application/json` requests JSON instead of HTML; sending `Accept-Encoding: gzip, deflate, br` compresses payloads (must be decompressed cleanly before hashing or parsing—Python `urllib` does **not** auto-decompress `gzip` unless checked, whereas `requests`/`httpx` do!).

## 3. Commands & Demonstration (`Local processing` | `Read-only` against loopback)

Inspect headers, status transitions, and `Accept` content negotiation safely against `LAB-04-01`'s local HTTP server (`127.0.0.1`):

```bash
# Label: Local processing | Read-only (loopback test server)
# Fetch headers without auto-following redirects so 301/302 Location targets are visible
curl -sS -I --max-time 5 http://127.0.0.1:8781/legacy-notice
```
Expected output highlights `HTTP/1.1 302 Found` and `Location: /api/v1/notices`.

## 4. Common Mistakes, Limitations & Troubleshooting

- **Mistake 1**: Using `urllib.request` with `Accept-Encoding: gzip` without decompressing `Content-Encoding: gzip` bytes—causing `UnicodeDecodeError` or `JSONDecodeError`.
- **Mistake 2**: Confusing `200 OK` HTML error pages ("Soft 404" or JavaScript login shell) with genuine API success—always check `Content-Type` and validate payload schema!
- **GOSI Alignment**: `GOSI-OBJ-03`, `GOSI-OBJ-02`.

## 5. Practical Lab, Knowledge Check & References

Complete [`LAB-04-01`: HTTP Investigation](../labs/lab-04-01-http-investigation/README.md).
1. Why must automated OSINT collectors inspect `Location` headers instead of blindly enabling unbounded redirect following?
2. What distinguishes `HTTP 401` from `HTTP 403` and `HTTP 429`?
- **References**:
  1. RFC 9110: HTTP Semantics (<https://www.rfc-editor.org/rfc/rfc9110>, accessed 2026-12-17).
  2. RFC 9113: HTTP/2 (<https://www.rfc-editor.org/rfc/rfc9113>, accessed 2026-12-17).

**Next Lesson**: [`04-03`: HTML, DOM, and Structured Web Data](04-03-html-dom-and-structured-web-data.md)
