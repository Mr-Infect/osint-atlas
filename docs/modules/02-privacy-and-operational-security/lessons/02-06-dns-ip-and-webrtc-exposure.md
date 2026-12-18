# Lesson 02-06: DNS, IP, and WebRTC Exposure

- **Lesson ID**: `02-06`
- **Estimated Study Duration**: 135 minutes
- **Prerequisites**: [`02-05`](02-05-cookies-storage-and-tracking.md)

## 1. Why Network-Layer Leaks Defeat Browser Privacy

Suppose you configure an HTTP proxy or corporate VPN in your browser, assuming the target only sees the proxy's IP address. Yet two classic protocol-level leaks routinely betray your real network location: **DNS leaks** (resolving domain names through your ISP or local corporate DNS server *outside* the tunnel) and **WebRTC ICE leaks** (peer-to-peer UDP/STUN negotiation bypassing HTTP proxies to reveal both your local LAN IP and your public ISP IP).

## 2. Internal Working Principles

### DNS Resolution, Caching & Encrypted Transports (DoH / DoT)
When an application needs the IP address for `portal.example`:
1. **Local Stub Cache & `/etc/hosts`**: OS checks memory cache (e.g., `systemd-resolved`) and local hosts file.
2. **Stub-to-Recursive Query (`UDP/53` or `TCP/53` — "Do53")**: Plaintext DNS reveals every queried domain to your local Wi-Fi operator, ISP, and corporate DNS resolver. Worse: if a VPN tunnel fails to override `resolv.conf` or if a Windows interface metric prefers the physical adapter, DNS queries go straight to your ISP (**DNS leak**).
3. **Authoritative Resolution**: If uncached, the recursive resolver queries Root → TLD (`.example`) → Authoritative Nameservers. If the target operates its own authoritative nameservers, unusual subdomain queries hit their logs directly!
4. **Encrypted DNS**:
   - **DNS over TLS (DoT, RFC 7858)**: Wraps DNS inside a dedicated TLS session on **TCP port 853**. Protects local LAN/ISP eavesdropping, though port 853 traffic is easily identifiable as DNS.
   - **DNS over HTTPS (DoH, RFC 8484)**: Encapsulates DNS wire messages inside standard **HTTPS on TCP port 443**, blending with web traffic and routing to a chosen DoH resolver. *Warning*: DoH moves query visibility from your ISP to the DoH provider—it does **not** hide your IP from the target HTTP server, nor does it protect if the browser's built-in DoH sends traffic outside a local SOCKS/Tor proxy!

### WebRTC & ICE Candidate Gathering
WebRTC (Web Real-Time Communication) enables browser-to-browser audio, video, and data channels (`RTCPeerConnection`). To punch through home NAT routers, WebRTC uses **ICE (Interactive Connectivity Establishment)** with **STUN** servers:
- **Host Candidate**: Your local LAN interface IP (e.g., `192.168.1.45` or `.local` mDNS alias in modern browsers).
- **Server-Reflexive (`srflx`) Candidate**: Your real public WAN IP observed by an external STUN server over **UDP**. Because browser `HTTP_PROXY` / `SOCKS` settings often proxy *TCP HTTP/HTTPS* while UDP STUN packets bypass the proxy directly out the host network card, a malicious or tracking page running 15 lines of JavaScript can discover your real residential IP even behind an HTTP proxy!

```mermaid
sequenceDiagram
    participant B as "Browser (Behind HTTP Proxy)"
    participant P as "HTTP Proxy (TCP)"
    participant S as "External STUN Server (UDP/3478)"
    participant T as "Target Web Page JS"
    B->>P: HTTP GET /page (Proxy IP visible)
    T->>B: Execute RTCPeerConnection + createOffer()
    B-->>S: Direct UDP STUN Binding Request (Bypasses HTTP Proxy!)
    S-->>B: XOR-MAPPED-ADDRESS = Real Public WAN IP
    B->>T: Reports ICE srflx candidate (Real IP leaked!)
```
*Caption: How WebRTC UDP STUN Bypasses HTTP Proxies to Leak Real Public IP Addresses (original diagram).*

## 3. Commands, Inspection & Verification (`Local processing` | `Read-only`)

Use our sanitized DNS log analyzer (`osint-dnslog`) to audit DNS query logs for leaks and canary queries, and verify DNS resolver paths locally with `dig`:

```bash
# Label: Local processing | Read-only
# Analyze a sanitized DNS log fixture for plaintext leaks, high-entropy canary subdomains, and anomalies
.venv/bin/osint-dnslog 02-privacy-and-operational-security/labs/lab-02-04-dns-and-webrtc-exposure-analysis/fixtures/sanitized-dns.log
```

Inspect local packet captures or loopback DNS safely (`Local processing` | `Read-only`):
```bash
# Label: Local processing | Read-only
# Read an offline PCAP fixture with tcpdump instead of sniffing live shared networks
tcpdump -nn -r sample-dns.pcap 'port 53 or port 853'
```
- `-nn`: Do not resolve hostnames or port names (prevents accidental DNS lookups *while* reading a capture!).
- `-r`: Read from offline file rather than capturing live traffic.

## 4. Mitigations & Limitations

1. **SOCKS5 Hostname Resolution**: When using `curl --socks5` vs. `curl --socks5-hostname`, **always** use `--socks5-hostname` (or `socks5h://`) so DNS resolution happens at the proxy exit—otherwise `curl` resolves DNS locally *before* contacting the proxy!
2. **WebRTC Hardening**: Inside research Firefox profiles, set `media.peerconnection.enabled = false` in `about:config` (note: Tor Browser disables/restricts WebRTC by default) OR verify full VM-level tunnel enforcement where *all* host UDP/TCP egress is forced through the tunnel interface with firewall kill-switch rules.
3. **Limitation**: Disabling `media.peerconnection.enabled` breaks browser-based video calls and increases fingerprint distinctiveness on standard Firefox; use Tor Browser or VM-level firewall routing when stealth is required.

## 5. Practical Laboratory & Knowledge Checks

Complete [`LAB-02-04`: DNS and WebRTC Exposure Analysis](../labs/lab-02-04-dns-and-webrtc-exposure-analysis/README.md).

**Knowledge Check**:
1. What is the difference between `curl --socks5 127.0.0.1:9050` and `curl --socks5-hostname 127.0.0.1:9050`?
2. Why does `tcpdump -nn` matter operationally when analyzing a captured packet trace?
3. Why can DoH (`443/TCP`) still fail to prevent target attribution?

## 6. References

1. RFC 8484: DNS Queries over HTTPS (DoH) (<https://www.rfc-editor.org/rfc/rfc8484>, accessed 2026-12-16).
2. BIND 9 `dig` Documentation (<https://kb.isc.org/>, accessed 2026-12-16).
3. tcpdump Manual (<https://www.tcpdump.org/manpages/tcpdump.1.html>, accessed 2026-12-16).

**Next Lesson**: [`02-07`: VPN, Proxy, and Tor Architecture](02-07-vpn-proxy-and-tor-architecture.md)
