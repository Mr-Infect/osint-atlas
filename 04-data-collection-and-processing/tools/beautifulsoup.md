# Tool Guide: `BeautifulSoup` (`bs4`)

- **Tool Name**: `beautifulsoup4`
- **Purpose**: Python HTML/XML DOM parser transforming messy real-world HTML into a navigable tree supporting CSS selectors (`.select()`) and tag filters (`.find_all()`).
- **Official Documentation**: <https://www.crummy.com/software/BeautifulSoup/bs4/doc/>
- **License**: MIT
- **Installation (`Environment modification`)**: `pip install beautifulsoup4 lxml` inside `.venv`.
- **Internal Working Principles**: Wraps pluggable parsers (`html.parser` [stdlib], `lxml` [fast C], `html5lib` [browser-accurate]) to build a tree of `Tag` and `NavigableString` nodes.
- **Limitations & When NOT to Use**: Does **not** execute HTTP fetches by itself and does **not** run JavaScript or support XPath (use `lxml` for XPath; inspect DevTools XHR/Playwright for JS-rendered DOMs).
- **Alternatives**: `lxml.html`, `selectolax`, `osint-extract` (stdlib fallback).
- **Associated Labs**: `LAB-04-02` (`GOSI-OBJ-03`, `SEC497-S2-02`).
- **Last Verified Date**: `2026-12-17`
