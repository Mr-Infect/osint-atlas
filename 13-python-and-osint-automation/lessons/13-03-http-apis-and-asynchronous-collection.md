# Chapter 13-03: Resilient HTTP APIs & Bounded Async Collection

- **Alignment**: `GOSI-OBJ-03` (`SEC497-S5-03` automation triage foundations + Supplementary Engineering Specialization)
- **Execution Mode**: `Local processing` (`<= 8 GB RAM`, stdlib + SQLite + `.venv`)

![Architecture](../assets/asynchronous-collection.svg)

## Engineering Walkthrough & Architecture

Approved OSINT API clients must respect source infrastructure: configure explicit `connect`/`read` timeouts, honor HTTP `429 Retry-After` headers with jittered exponential backoff, track `ETag`/`If-None-Match` conditional caching, enforce byte size caps (`max_bytes`), reject non-allowlisted hosts (`SSRF protection`), and bound `asyncio` concurrency using `asyncio.Semaphore(N)`.

**Strict Boundary**: Never implement CAPTCHA bypassing, rate-limit evasion proxies, or unconsented crawling.

## Commands & Verification (`Local processing`)

```bash
.venv/bin/osint-db --db lab-work/demo.sqlite migrate
.venv/bin/osint-run-pipeline 12-intelligence-analysis-and-reporting/datasets/m12_sources.json --case-id DEMO
.venv/bin/osint-corpus "anon_paste_W" --db lab-work/atlas_intel.sqlite
```

## Security & Legal Guardrails
- Never fetch external non-allowlisted URLs automatically, bypass CAPTCHAs, execute evidence scripts, or deserialize untrusted pickles.

## Authoritative References
- [Module 13 Sources](../references/SOURCES.md)
