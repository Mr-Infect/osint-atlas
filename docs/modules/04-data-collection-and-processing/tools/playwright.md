# Tool Guide: `Playwright`

- **Tool Name**: Playwright for Python
- **Purpose**: Cross-browser automation library (Chromium, Firefox, WebKit) enabling reliable extraction from JavaScript-rendered web apps, deterministic selector waits, and live XHR/Fetch response interception.
- **Official Documentation**: <https://playwright.dev/python/>
- **License**: Apache 2.0 (code) / CC BY 4.0 & MIT (docs)
- **Installation (`Environment modification`)**: `pip install playwright && playwright install chromium` inside `.venv`.
- **Internal Working Principles**: Communicates over WebSocket DevTools protocol; uses auto-waiting (`page.wait_for_selector(...)`) and `page.on("response", ...)` network hooks.
- **Low-RAM & Ethical Rules**: Always inspect DevTools XHR first (`LAB-04-04`) before spawning Chromium (~300–500 MB RAM). Always close browser contexts (`with sync_playwright()`). Never use Playwright to solve/bypass CAPTCHAs or login barriers.
- **Alternatives**: Inspecting underlying JSON APIs directly via `HTTPX`/`curl`, Selenium.
- **Associated Labs**: `LAB-04-04` (`GOSI-OBJ-03`, `SEC497-S2-02`).
- **Last Verified Date**: `2026-12-17`
