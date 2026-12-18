# Tool Guide: `HTTPX`

- **Tool Name**: `httpx`
- **Purpose**: Modern Python HTTP client offering a `requests`-compatible synchronous API alongside `asyncio` (`AsyncClient`) and native **HTTP/2** (`pip install httpx[http2]`).
- **Official Documentation**: <https://www.python-httpx.org/>
- **License**: BSD 3-Clause
- **Installation (`Environment modification`)**: `pip install httpx` inside `.venv`.
- **Important Difference from `requests`**: In `HTTPX`, `follow_redirects` defaults to **`False`** (safer for OSINT!) and strict explicit timeouts (`timeout=10.0`) are enforced by default (`5.0s`!).
- **Practical Snippet (`Local processing` against `127.0.0.1`)**:
  ```python
  import httpx
  with httpx.Client(timeout=10.0, follow_redirects=False) as client:
      r = client.get("http://127.0.0.1:8781/api/v1/records")
  ```
- **Limitations & When NOT to Use**: Does not execute browser JavaScript; rate-limit `asyncio` tasks with `asyncio.Semaphore` so concurrency never overwhelms endpoints.
- **Associated Labs**: `LAB-04-01`, `LAB-04-03` (`GOSI-OBJ-03`).
- **Last Verified Date**: `2026-12-17`
