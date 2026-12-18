# Tool Guide: Firefox Developer Tools

- **Tool Name**: Firefox Developer Tools
- **Purpose**: Built-in browser instrumentation for inspecting outbound HTTP headers, cookies, Web Storage, TLS certificates, DOM requests, and tracker redirects without external proxies.
- **Official Documentation**: <https://firefox-source-docs.mozilla.org/devtools-user/>
- **License**: Mozilla Public License 2.0 (MPL-2.0)
- **Maintenance Status**: Active (bundled in Firefox & Tor Browser)
- **Supported Operating Systems**: Linux, macOS, Windows
- **Architecture & Internal Working Principles**: Runs inside Firefox's multi-process debugger server (`about:devtools`), hooking browser network channels (`nsIHttpChannel`) and per-origin storage backends before/after TLS wrapping.
- **Installation**: Included natively in Firefox (`F12` or `Ctrl+Shift+I`). Dedicated research profile creation (`Environment modification`): `firefox -P osint-research --no-remote`.
- **Important Panels & Options**:
  - **Network (`Ctrl+Shift+E`)**: Enable **Persist Logs** and **Disable Cache**; inspect **Headers** (raw request/response), **Cookies**, **Timing**, and **Security** (TLS cipher/SANs).
  - **Storage (`Shift+F9`)**: Inspect `Cookies`, `Local Storage`, `Session Storage`, `IndexedDB`, and `Cache Storage` per partitioned origin.
  - **Settings (`F1`)**: Toggle *Disable HTTP Cache (when toolbox is open)* to test clean cold-cache requests.
- **Practical Usage (`Local processing` | `Read-only` against `127.0.0.1`)**:
  1. Start `.venv/bin/osint-exposure-server --port 8765`.
  2. Open `http://127.0.0.1:8765/tracker` with DevTools Network + Storage open.
  3. Inspect `Set-Cookie: atlas_sid=...`, `ETag`, and `localStorage.atlas_synthetic_uid`.
- **Expected Output & Interpretation**: Verify whether `HttpOnly`, `SameSite`, and partitioned keys appear on cookies, and confirm no unexpected third-party domains fire on reload.
- **Limitations & When NOT to Use**: DevTools does **not** capture non-browser OS traffic (DNS leaks triggered by OS resolvers or background apps); pair with `tcpdump`/Wireshark for wire-level verification. In Tor Browser at `Safest` security level, certain JS inspection features behave differently.
- **Free Alternatives**: Chromium DevTools, `mitmproxy` (local lab proxy).
- **Associated Labs**: `LAB-02-02`, `LAB-02-03` (`GOSI-OBJ-02`).
- **Last Verified Date**: `2026-12-16`
