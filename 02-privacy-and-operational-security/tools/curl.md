# Tool Guide: `curl`

- **Tool Name**: `curl`
- **Purpose**: Command-line data transfer client for inspecting raw HTTP/HTTPS headers, TLS handshakes, redirects, cookies, and SOCKS5 proxy behavior reproducibly.
- **Official Documentation**: <https://curl.se/docs/manpage.html>
- **License**: MIT / curl license
- **Maintenance Status**: Active
- **Supported Operating Systems**: Linux, macOS, Windows
- **Architecture & Internal Working Principles**: Built on `libcurl`, explicitly exposing every protocol stage (DNS lookup, TCP connect, TLS handshake, HTTP headers, body) without executing browser JavaScript or rendering tracking pixels.
- **Installation**: Preinstalled on Ubuntu/macOS/Windows 11 (`sudo apt install -y curl`).
- **Important Parameters**:
  - `-I` (`--head`): Fetch headers only without downloading potentially risky response bodies.
  - `-v`: Verbose protocol trace (`>` outbound request headers, `<` inbound response headers, `*` TLS info).
  - `-sS`: Silent progress bar while still showing errors.
  - `--max-time <sec>`: Mandatory network timeout to prevent script hangs.
  - `--socks5-hostname <host:port>`: Route **both** DNS resolution and TCP through SOCKS5 proxy (never use plain `--socks5` if DNS leaks matter!).
  - `-L`: Follow redirects (**use cautiously**: redirects can cross domains and leak `Referer` or hit canary URLs!).
- **Practical Commands (`Local processing` | `Read-only` against local lab server)**:
  ```bash
  # Inspect local exposure server headers without executing JS or persisting cookies
  curl -sS -v --max-time 5 http://127.0.0.1:8765/api/headers
  ```
- **Output Interpretation**: Examine `Set-Cookie`, `Location` (redirects), `ETag`, and `Server` headers; compare `curl`'s default `User-Agent: curl/...` against browser expectations.
- **Limitations & When NOT to Use**: Does not execute client-side JavaScript or gather WebGL/DOM content; TLS fingerprint differs from standard browsers.
- **Free Alternatives**: `wget`, Python `urllib` / `requests` / `httpx`.
- **Associated Labs**: `LAB-02-02`, `LAB-02-03` (`GOSI-OBJ-02`, `GOSI-OBJ-03`).
- **Last Verified Date**: `2026-12-16`
