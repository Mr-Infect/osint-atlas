# LAB-04-03 Hints

- Notice `osint-collect` reads `OSINT_API_TOKEN` from the environment (`--token-env`) rather than requiring tokens in shell command lines.
- `401` is a permanent auth failure (`RuntimeError`), whereas `429` triggers `Retry-After` backoff!
