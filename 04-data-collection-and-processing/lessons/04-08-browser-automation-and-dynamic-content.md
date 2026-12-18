# Lesson 04-08: Browser Automation and Dynamic Content

- **Lesson ID**: `04-08`
- **Estimated Study Duration**: 120 minutes
- **Prerequisites**: [`04-07`](04-07-web-scraping-methodology.md)

## 1. Why Modern Sites Render Empty HTML to `curl`

Single-Page Applications (React, Vue, Angular) frequently return an empty `<div id="app"></div>` shell over initial HTTP `GET`, then run JavaScript in the browser to fetch JSON from an internal `/api/...` endpoint and populate the DOM dynamically. Understanding this execution flow lets analysts either query the clean JSON endpoint directly (fast, lightweight) or use headless browser automation (**Playwright**) cleanly when dynamic rendering is required.

## 2. Internal Working Principles: Network Inspection First, Playwright Second

```mermaid
flowchart LR
    U["Target Dynamic Page"] --> DEV["1. Inspect DevTools Network -> Fetch/XHR"]
    DEV --> API{"Clean Public JSON Endpoint Found?"}
    API -- Yes --> HTTP["Use Lightweight HTTP Client (curl / httpx / osint-collect)"]
    API -- No --> PW["2. Use Playwright Headless Chromium (Wait for Selector/NetworkIdle)"]
    PW --> CAP["Capture Rendered DOM + Intercepted JSON Responses -> Save Raw + Hash"]
```
*Caption: Dynamic Content Collection Decision Flow — XHR Discovery Before Headless Automation (original diagram).*

### How Playwright Works Internally
**Playwright** drives Chromium, Firefox, or WebKit out-of-process over the DevTools/WebSocket debugging protocol:
- **Auto-Waiting**: `page.wait_for_selector("table.filings tbody tr")` waits deterministically for JS hydration instead of brittle `time.sleep(5)` guesses.
- **Network Interception (`page.on("response", ...)`)**: Captures the exact JSON payloads returned by background `fetch()`/`XHR` calls cleanly—often avoiding messy DOM parsing altogether!
- **Low-RAM Caution (4–8 GB Systems)**: Each headless Chromium instance consumes ~250–600 MB RAM. Always close browser contexts (`with sync_playwright() as p: ... browser.close()`) and block heavy unneeded image/video fonts when extracting text!

## 3. Practical Laboratory & Knowledge Checks

Complete [`LAB-04-04`: Dynamic Website Analysis](../labs/lab-04-04-dynamic-website-analysis/README.md) to inspect a local JS-rendered website (`127.0.0.1`) that populates entity records via `/api/dynamic-records`, comparing `curl` static HTML output vs. dynamic XHR/Playwright extraction.

- **Common Mistake**: Using `time.sleep()` instead of deterministic selector/network waits, or bypassing CAPTCHAs/anti-bot gates (strictly prohibited—stop and report block if gated).
- **GOSI Alignment**: `GOSI-OBJ-03`, `SEC497-S2-02`.
- **Questions**:
  1. Why should an analyst inspect DevTools `Network -> Fetch/XHR` *before* writing a Playwright DOM scraper?
  2. Why does `curl` return `<div id="results">Loading...</div>` on a Single-Page Application?
- **References**:
  1. Playwright Python Documentation (<https://playwright.dev/python/>, accessed 2026-12-17; Apache 2.0 / CC BY 4.0).

**Next Lesson**: [`04-09`: Regular Expressions and Text Processing](04-09-regular-expressions-and-text-processing.md)
