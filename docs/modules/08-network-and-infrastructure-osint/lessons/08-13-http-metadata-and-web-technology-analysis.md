# Lesson 08-13: HTTP Metadata and Web Technology Analysis

**Lesson ID:** `08-13` | **Estimated Study Duration:** 90 minutes | **Prerequisites:** `04-02`, `08-01` | **GOSI Alignment:** `GOSI-OBJ-03`, `GOSI-OBJ-05`

## Learning Objectives
1. Extract and interpret HTTP response headers (`Server`, `Via`, `X-Cache`, `Content-Security-Policy`, `Strict-Transport-Security`, `Set-Cookie`) safely via offline telemetry or direct authorized probes.
2. Profile front-end frameworks, web servers, CDNs, and reverse proxies (`Wappalyzer` / `URLScan` models) alongside cookie attributes and redirect chains.
3. Identify deceptive headers, reverse-proxy header rewriting, and versioning gaps that limit technology fingerprinting reliability.

---

## 1. Web Telemetry & What HTTP Headers Reveal
Every HTTP response returns structured key-value metadata ahead of the HTML body (`RFC 9110`). While browsers render the body visually, OSINT analysts inspect headers first—using cached scans (`URLScan.io`, `Wayback` HTTP headers) passively or read-only `curl -I` queries within authorized scope:

| HTTP Header | Primary Function | OSINT Analytical Clues |
|---|---|---|
| `Server` | Identifies origin or reverse-proxy daemon (`nginx`, `cloudflare`) | Edge proxies often overwrite or suppress origin `Server` banners cleanly |
| `Via` / `X-Cache` | Proxy chain routing & cache hit status (`HIT from edge-pop`) | Reveals upstream CDN layer separating client from origin compute |
| `Location` (`301/302/308`) | Redirect destination target | Exposes brand consolidations, regional portals, or tracking hop domains |
| `Content-Security-Policy` | Restricts allowed script/frame/connect origins | Discloses analytics endpoints, SaaS APIs, and trusted partner domains cleanly! |
| `Set-Cookie` | Session & preference cookies (`JSESSIONID`, `PHPSESSID`, `cf_bm`) | Infers backend stack (`Java`, `PHP`, `ASP.NET`) or edge security proxy |
| `Strict-Transport-Security` | HTTPS enforcement policy (`HSTS`) | Shows mature TLS hygiene vs unhardened staging deployments |

## 2. Web Technology Profiling (`Wappalyzer` & Structural Matching)
Automated stack analyzers inspect multiple signals beyond `Server`:
1. **Response Headers**: `X-Powered-By`, `X-Generator` (`WordPress`, `Drupal`), `X-Amz-Cf-Id` (CloudFront).
2. **HTML DOM & Script Paths**: `/wp-content/`, `__NEXT_DATA__`, `<meta name="generator">`, hashed asset filenames (`bundle.[hash].js`).
3. **DNS CNAME & Cookie Prefixes**: Paired together, passive HTML archives + headers profile stack architecture without running aggressive directory scanners.

> **Important Note on Favicon & Body Hashes:** Identical favicon hashes (`MurmurHash3` in `Shodan`) or distinct `GTM-XXXXXX` analytics IDs can suggest related web templates—yet widely shared open-source themes, default vendor pages, and CMS starter packs yield thousands of **false-positive links** unless corroborated by ownership records!

## 3. Safe Authorized Header Inspection (`Local processing` + Benign Reference)

```bash
# External network request (benign IANA reserved documentation site, read-only):
curl -sSI https://example.org | grep -iE '^(http|server|etag|cache-control|content-type):'

# Local processing: analyze saved HTTP header fixtures safely offline
.venv/bin/osint-headers 08-network-and-infrastructure-osint/datasets/synthetic_infra/http_responses.json
```

**Interpretation Guidelines:** Compare `http_responses.json` `Server` and `Via` headers with `DNS CNAME` targets before claiming a specific backend OS or version. Reverse proxies routinely strip or rewrite internal `X-Powered-By` headers, and administrators sometimes spoof custom `Server` strings intentionally.

## 4. Limitations & Common Mistakes
- **Over-Trusting Missing Patch Versions**: Modern Linux distributions (`Debian`, `Ubuntu`, `RHEL`) backport security patches while keeping the base header version number frozen (`nginx/1.24.0`); OSINT banner checks cannot prove vulnerability without authorized patch verification!
- **Cookie / CSP Misinterpretation**: A third-party analytics domain inside `Content-Security-Policy` confirms *client integration*, not corporate affiliation.

## 5. Key Takeaways & References
- `Content-Security-Policy`, `Location`, `Via`, and `Set-Cookie` expose architectural integrations reliably, while reverse proxies mask origin software versions cleanly.
- IETF `RFC 9110` (`HTTP Semantics`, [https://datatracker.ietf.org/doc/html/rfc9110](https://datatracker.ietf.org/doc/html/rfc9110)) & Wappalyzer Docs ([https://www.wappalyzer.com/docs/](https://www.wappalyzer.com/docs/))
- **Next Lesson:** [08-14: Email Headers, SPF, DKIM, and DMARC](08-14-email-headers-spf-dkim-and-dmarc.md)
