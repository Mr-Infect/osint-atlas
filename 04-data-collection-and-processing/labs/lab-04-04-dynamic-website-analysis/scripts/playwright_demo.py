"""Reference Playwright script for LAB-04-04 (optional when playwright + chromium installed)."""

from __future__ import annotations


def collect_dynamic_with_playwright(url: str) -> list[str]:
    """Wait for JS table hydration and extract rendered rows via Playwright."""
    from playwright.sync_api import sync_playwright  # type: ignore[import-not-found]

    rows: list[str] = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url, wait_until="networkidle", timeout=10000)
        page.wait_for_selector("#dyn-table tbody tr", timeout=5000)
        for tr in page.query_selector_all("#dyn-table tbody tr"):
            rows.append(tr.inner_text())
        browser.close()
    return rows
