# Tool Guide: `Tor Browser` (Hardened Dark Web Security Profile)

*Extends [Module 02 Tor Browser Guide](../../02-privacy-and-operational-security/tools/tor-browser.md) for Dark Web Specialization.*

- **Official Documentation**: [Tor Browser User Manual](https://tb-manual.torproject.org/) | **License**: MPL-2.0 / GPL / Open Source | **Verified**: `2026-12-17`
- **Interaction Tier**: `External network request` (Tor circuits) or `Isolated Cyber Range`.

## Critical Settings & Limitations
- Switch **Security Level -> `Safest`** (`NoScript` blocks all JavaScript, WebAssembly, SVG animations, and remote fonts universally).
- Never double-click downloaded PDFs or Office docs from inside Tor Browser; transfer safely to isolated offline analysis containers (`10-09`).
- Use **New Identity (`Ctrl+Shift+U`)** cleanly between unrelated investigations.
