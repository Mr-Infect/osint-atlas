# Tool Guide: Python `requests`

- **Tool Name**: `requests`
- **Purpose**: Synchronous Python HTTP client library for readable REST API requests, custom headers, session cookie persistence, and automatic gzip/deflate decoding.
- **Official Documentation**: <https://requests.readthedocs.io/>
- **License**: Apache 2.0
- **Installation (`Environment modification`)**: `pip install requests` inside `.venv`.
- **Critical OSINT Defaults**: Always pass `timeout=10`, disable `allow_redirects=False` when inspecting redirect chains, configure `urllib3.util.retry.Retry` on `HTTPAdapter` (status `429, 502, 503`), and load Bearer keys from `os.environ`.
- **Limitations & When NOT to Use**: Synchronous only and does **not** support HTTP/2 (`h2`) natively—use `HTTPX` for async concurrency or HTTP/2, and use `Playwright` only when JS execution is strictly required.
- **Alternatives**: `HTTPX`, Python stdlib `urllib.request`, `osint-collect`.
- **Associated Labs**: `LAB-04-01`, `LAB-04-03` (`GOSI-OBJ-03`).
- **Last Verified Date**: `2026-12-17`
