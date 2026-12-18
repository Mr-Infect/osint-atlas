# Cheat Sheet: Privacy, Exposure Vectors & OPSEC Controls

## 1. Privacy vs. Anonymity
- **Privacy** = Confidentiality of content (`TLS`, `DoH`, `GnuPG`). Target still sees your IP unless routed.
- **Anonymity** = Unlinkability within a uniform anonymity set (`Tor Browser` + compartmentalized behavior).

## 2. High-Risk Exposure Vectors & Fixes
| Vector | Why It Leaks | Control |
|---|---|---|
| `curl --socks5` | Resolves DNS locally before proxy! | Use `curl --socks5-hostname` (`socks5h://`) |
| `Referer` header | Leaks internal wiki/doc URL | Open links in clean tab / `Referrer-Policy` |
| WebRTC `srflx` | UDP STUN bypasses HTTP proxy | Disable `media.peerconnection.enabled` or VM firewall kill-switch |
| `User-Agent` spoofing | Mismatches `Sec-CH-UA*` & TLS JA3/JA4 | Use uniform Tor Browser or unmodified compartment |
| `exiftool -all=` on PDF | Leaves incremental metadata bytes | Linearize (`qpdf`) / flatten pages cleanly |
| Chat link paste | Slack/Teams unfurl bot fires canaries | Defang URLs (`hxxps://example[.]org`) |
