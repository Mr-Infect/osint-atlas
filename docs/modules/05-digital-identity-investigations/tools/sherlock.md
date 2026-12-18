# Tool Guide: Sherlock

- **Official Repository:** https://github.com/sherlock-project/sherlock
- **License:** MIT License
- **Maintenance Status:** Actively maintained by community (Last verified: `2026-12-17`)
- **Supported OS:** Linux, macOS, Windows (Python >= 3.9, `pipx` / `.venv`)
- **Associated Module & Labs:** Module 05 (`05-03`, `05-09`), `LAB-05-01`

## 1. Purpose & Internal Working Principles
Sherlock queries hundreds of public web platforms listed in its `resources/data.json` manifest to check whether a candidate username path responds like an active profile vs. a missing account. Each site entry configures a URL template (`https://site.example/u/{}`) and detection method (`status_code`, `message` error string, or `response_url` redirect).

## 2. Example Syntax & Important Parameters
```bash
# Command Type: External network request (documented syntax ONLY - do not execute blindly in offline labs!)
# Always limit timeouts, avoid unthrottled flooding, and save raw JSON/CSV reports:
sherlock --timeout 5 --csv --folderoutput ./sherlock-out synthetic_handle_example
```
- `--timeout 5`: Prevents hanging sockets on unresponsive servers.
- `--csv` / `--json`: Produces machine-readable output for downstream manual verification instead of relying on terminal green checkmarks.
- `--proxy socks5://...`: Optional routing when using approved isolated research exits (note: shared exit IPs face aggressive rate limits and WAF blocks!).

## 3. Output Interpretation & High-Severity Limitations
1. **Existence != Common Ownership**: Finding `m_ellis_sec` across 18 platforms does **not** connect them to one person without corroborating bio, cryptographic, domain, or temporal ties.
2. **Signature Rot (`Soft-404s`)**: Whenever a site updates HTML markup or switches to client-side JavaScript rendering, Sherlock's static pattern triggers false positives or silent false negatives until maintainers patch `data.json`.
3. **WAF False Negatives**: Sites protected by anti-bot interstitials return HTTP `403`/`503`/`429` directly to Python HTTP clients, causing real accounts to disappear from results.

## 4. When NOT to Use Sherlock
- Never run Sherlock on high-collision dictionary words (`admin`, `alex`, `david`, `test`).
- Never copy Sherlock terminal output unverified into an intelligence report or client escalation.
- **Free Complementary / Alternative Tools**: `osint-resolve` (offline multi-field verification), manual `curl -I` / browser inspection on high-value target sites.
