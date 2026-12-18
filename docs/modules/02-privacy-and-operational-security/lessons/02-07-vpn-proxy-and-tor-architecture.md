# Lesson 02-07: VPN, Proxy, and Tor Architecture

- **Lesson ID**: `02-07`
- **Estimated Study Duration**: 135 minutes
- **Prerequisites**: [`02-06`](02-06-dns-ip-and-webrtc-exposure.md)

## 1. Why Network Routing Architecture Determines Trust

VPNs, proxies, and Tor are often grouped together as "privacy tools," yet they solve completely different trust problems. Choosing the wrong transport wastes time or creates fatal trust assumptions—for instance, trusting a free commercial VPN to hide sensitive journalism research when the VPN provider itself logs every connection.

## 2. Internal Working Principles

### A. VPN Tunneling (Single-Hop Encrypted Tunnel)
A VPN creates an encrypted OS-level tunnel (e.g., WireGuard over UDP or OpenVPN over UDP/TCP) between your device and one VPN gateway server:
- **What it hides**: Your ISP sees encrypted packets going only to the VPN server IP; destination websites see the VPN server's IP instead of yours.
- **Trust Model**: You **shift trust** from your ISP to the VPN provider. The VPN server sees *both* your real source IP *and* every destination IP/SNI you visit.
- **OSINT Reality**: Shared commercial VPN exit IPs are heavily listed in abuse/proxy databases, frequently triggering Cloudflare/WAF CAPTCHAs.

### B. Proxy Protocols (Application / Session Hop)
- **HTTP/HTTPS Proxy (`CONNECT`)**: Proxies only applications configured to honor `HTTP_PROXY`/`HTTPS_PROXY`. Unconfigured tools or raw UDP traffic ignore it completely.
- **SOCKS5 (`RFC 1928`)**: Session-layer proxy supporting arbitrary TCP (and optional UDP). Crucial distinction: `socks5://` resolves DNS locally before sending the IP to the proxy; `socks5h://` delegates hostname resolution to the proxy.

### C. Tor & Onion Routing (Multi-Hop Distributed Trust)
Tor separates **who you are** from **where you go** across a three-hop circuit built with layered (telescoping) TLS + symmetric encryption:
1. **Guard / Entry Relay**: Knows your real IP address, sees encrypted onion traffic, does **not** know your destination.
2. **Middle Relay**: Knows only Guard and Exit; knows neither your real IP nor destination.
3. **Exit Relay**: Decrypts the innermost Tor layer and connects to the public destination (over TLS if `https://`). Knows the destination, does **not** know your real IP. *Note*: If visiting plaintext `http://`, an untrusted exit relay can read or modify the HTTP body—always verify HTTPS!

```mermaid
flowchart LR
    U["Investigator (Tor Browser)"] -->|"Layer 1+2+3 Encrypted"| G["1. Guard Relay (Knows User IP, NOT Dest)"]
    G -->|"Layer 2+3 Encrypted"| M["2. Middle Relay (Knows Neither)"]
    M -->|"Layer 3 Encrypted"| E["3. Exit Relay (Knows Dest, NOT User IP)"]
    E -->|"HTTPS / TLS"| D["Public Destination Site"]
```
*Caption: Tor Three-Hop Onion Routing Trust Separation (original diagram).*

### Comparison Matrix

| Property | Commercial VPN | SOCKS5 Proxy | Tor Browser |
|---|---|---|---|
| **Trust Model** | Single provider sees source + destination | Single proxy sees source + destination | Distributed across 3 independent relays |
| **Traffic Scope** | OS-wide (if kill-switch & DNS configured) | Only proxy-aware apps | Tor Browser (isolated circuit per top-level site) |
| **Anti-Fingerprinting** | None (must harden browser separately) | None | Built-in uniform fingerprint & UTC timezone |
| **Performance / CAPTCHAs** | Fast; moderate CAPTCHAs | Fast; varies by egress IP | Higher latency; frequent CAPTCHAs on exit nodes |

## 3. Role in OSINT & Tool Selection

- **Use Tor Browser** for sensitive single-page manual inspections against Tier-2/3 targets where source IP unlinkability and uniform browser fingerprinting matter.
- **Use an isolated Cloud VM / Dedicated VPN** for high-volume structured API queries, public registries, or sites that aggressively block Tor exit nodes—provided your threat model permits the provider/cloud ASN to be visible.
- **Never** run high-rate automated scraping over Tor; it degrades shared volunteer bandwidth and triggers instant rate blocks.

## 4. Practical Commands & Verification (`Local processing` | `Read-only`)

Verify how `curl` behaves with explicit proxy flags and timeouts (`--max-time`):

```bash
# Label: Local processing | Read-only (dry-run demonstration of safe curl proxy syntax)
# Correct SOCKS5 syntax delegating DNS resolution to the proxy:
curl --socks5-hostname 127.0.0.1:9050 --max-time 15 -sS -I https://example.org
```
- `--socks5-hostname`: Forces remote DNS resolution through the SOCKS5 proxy, preventing local DNS leaks.
- `--max-time 15`: Prevents hanging scripts on stalled circuits.
- `-I`: Fetches HTTP response headers only (`HEAD`).

## 5. Common Mistakes, Limitations & Troubleshooting

- **Mistake 1: VPN + Tor ("Tor over VPN" misconception).** Adding a random free VPN *after* Tor (impossible without custom tunneling) or assuming a VPN fixes logging into your personal Gmail inside Tor Browser fails completely—account identity always overrides network anonymity.
- **Mistake 2: Tor Browser window maximizing.** Maximizing Tor Browser exposes your exact monitor resolution; leave the default letterboxed window dimensions intact.
- **Limitation**: End-to-end **timing/traffic-correlation attacks** by an adversary watching both your ISP uplink and the destination server remain outside Tor's low-latency protection model.

## 6. Ethical & Legal Boundaries

Use anonymity and privacy routing to protect lawful investigation confidentiality and researcher safety, never to abuse rate limits or conduct unauthorized scans (`ETHICS.md`).

## 7. Knowledge Check & Certification Alignment

- **GOSI Alignment**: `GOSI-OBJ-02`, `SEC497-S1-01`.
- **Questions**:
  1. Which single relay in a Tor circuit knows *both* your real IP address and your final destination? (Answer: None!)
  2. Why can an HTTP-only site viewed over Tor still expose credentials or tampering to an exit node?
  3. Why should automated bulk scrapers avoid using Tor exit nodes?
- **References**:
  1. Tor Browser Manual (<https://tb-manual.torproject.org/>, accessed 2026-12-16).
  2. curl Proxy Options (<https://curl.se/docs/manpage.html>, accessed 2026-12-16).

**Next Lesson**: [`02-08`: Research Environment Isolation](02-08-research-environment-isolation.md)
