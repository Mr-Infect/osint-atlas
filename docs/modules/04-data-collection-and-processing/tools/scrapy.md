# Tool Guide: `Scrapy`

- **Tool Name**: Scrapy
- **Purpose**: Asynchronous Python crawling and structured data-extraction framework (`Spider`, `Selector` CSS/XPath, `Item Pipeline`, JSONL/CSV feed exports).
- **Official Documentation**: <https://docs.scrapy.org/>
- **License**: BSD 3-Clause
- **Installation (`Environment modification`)**: `pip install scrapy` inside `.venv`.
- **Ethical Configuration Defaults**: Always enforce `ROBOTSTXT_OBEY = True`, `AUTOTHROTTLE_ENABLED = True`, `DOWNLOAD_DELAY >= 1.5`, and strict `allowed_domains` allowlists.
- **Limitations & When NOT to Use**: Overkill for single-page checks or REST APIs (`osint-collect` / `httpx` are simpler); does not execute JS natively without middleware (`scrapy-playwright`). Never use Scrapy to bypass `robots.txt` or anti-bot gates.
- **Associated Labs**: `LAB-04-02`, `LAB-04-06` (`GOSI-OBJ-03`, `SEC497-S2-02`).
- **Last Verified Date**: `2026-12-17`
