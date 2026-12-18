# Tool Guide: Chromium Developer Tools

- **Tool Name**: Chromium / Chrome DevTools
- **Purpose**: Built-in Blink/V8 inspector for auditing HTTP headers, Client Hints (`Sec-CH-UA*`), Storage Partitioning, Service Workers, and WebRTC/network behavior.
- **Official Documentation**: <https://developer.chrome.com/docs/devtools/>
- **License**: BSD 3-Clause (Chromium open-source components)
- **Maintenance Status**: Active
- **Supported Operating Systems**: Linux, macOS, Windows
- **Architecture & Internal Working Principles**: Hooks Chromium's Network Service (`net::URLRequest`) and Storage Partition subsystem over the Chrome DevTools Protocol (CDP), exposing live header mutations and third-party cookie blocking diagnostics.
- **Installation**: Bundled in Chromium/Chrome (`F12` or `Ctrl+Shift+I`). Launch isolated profile (`Environment modification`): `chromium --user-data-dir=/tmp/osint-prof --incognito`.
- **Important Panels & Options**:
  - **Network → Preserve log**: Retains redirect chains (`301`/`302`) and header transitions.
  - **Application → Storage**: Audits `Cookies`, `Local storage`, `Session storage`, `IndexedDB`, and **Service Workers** (crucial for catching background persistence!).
  - **Network → Copy as cURL**: Exports an observed request cleanly for reproducible CLI testing (inspect cookies/tokens before running!).
- **Practical Usage (`Local processing` | `Read-only`)**: Inspect `http://127.0.0.1:8765/` and confirm `Accept-CH` triggers Client Hints (`Sec-CH-UA-Platform`, `Sec-CH-UA-Arch`) on subsequent loads.
- **Expected Output & Interpretation**: Compare raw `User-Agent` vs. Client Hints headers in the Network panel to see how Chromium surfaces platform/architecture metadata when requested by a server.
- **Limitations & When NOT to Use**: Standard Chrome/Chromium does **not** enforce Tor Browser's uniform anti-fingerprinting set; never rely on default Chrome incognito mode for Tier-2/3 anonymity.
- **Free Alternatives**: Firefox Developer Tools, Playwright Inspector.
- **Associated Labs**: `LAB-02-02`, `LAB-02-03` (`GOSI-OBJ-02`).
- **Last Verified Date**: `2026-12-16`
