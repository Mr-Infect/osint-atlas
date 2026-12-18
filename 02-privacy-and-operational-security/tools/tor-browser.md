# Tool Guide: Tor Browser

- **Tool Name**: Tor Browser
- **Purpose**: Hardened Firefox-based browser routing all traffic through 3-hop Tor onion circuits with built-in anti-fingerprinting uniformity and per-site circuit isolation.
- **Official Documentation**: <https://tb-manual.torproject.org/>
- **License**: BSD 3-Clause / MPL-2.0 (Tor + Firefox components)
- **Maintenance Status**: Active (maintained by The Tor Project)
- **Supported Operating Systems**: Linux, macOS, Windows, Android
- **Architecture & Internal Working Principles**: Bundles a Tor daemon (`SOCKS5` on loopback), isolated per-first-party-domain circuits (Preventing cross-site IP correlation), `NoScript` security levels (`Standard`, `Safer`, `Safest`), disabled WebRTC/canvas leakage, forced UTC timezone, and letterboxed window sizing.
- **Installation (`Environment modification`)**: Download exclusively from <https://www.torproject.org/download/> and verify the developer **OpenPGP signature** before extracting (`gpg --verify`).
- **Important Operational Settings**:
  - **Security Level → Safer or Safest**: Disables JIT JavaScript and risky font/media parsers (`Safest` disables JS entirely on non-HTTPS/all sites).
  - **New Identity (`Ctrl+Shift+U`) vs. New Tor Circuit for this Site**: *New Circuit* refreshes exit IP for the active tab only; *New Identity* closes tabs, wipes cookies/cache, and rotates all circuits.
- **Output Interpretation & Limitations**: Even over Tor Browser, logging into a personally identifiable account or downloading and opening a PDF outside the sandbox breaks anonymity! Expect frequent Cloudflare/CAPTCHA challenges on shared exit relays.
- **When NOT to Use**: High-throughput automated scraping (degrades Tor network health and fails immediately on rate blocks) or accessing authorized APIs tied to your organization's static allowlisted IP.
- **Free Alternatives**: Tails OS (live USB routing all OS traffic over Tor), Mullvad Browser (Tor anti-fingerprinting without Tor network routing, paired with VPN).
- **Associated Labs**: `LAB-02-02`, `LAB-02-04` (`GOSI-OBJ-02`, `SEC497-S5-04`).
- **Last Verified Date**: `2026-12-16`
