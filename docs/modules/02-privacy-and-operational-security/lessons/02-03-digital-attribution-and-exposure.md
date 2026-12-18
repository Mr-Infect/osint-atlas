# Lesson 02-03: Digital Attribution and Exposure

- **Lesson ID**: `02-03`
- **Estimated Study Duration**: 120 minutes
- **Prerequisites**: [`02-02`](02-02-operational-security-lifecycle.md)

## 1. What Digital Attribution Is and Why It Matters

**Digital attribution** is the process by which a remote service, platform, or network observer links investigative traffic back to an analyst, organization, device, or separate investigation. **Attribution management** is the deliberate engineering of your observable footprint so that traffic either appears unremarkable (blending into standard public users) or cleanly compartmentalized to a non-attributable research identity—without breaking platform rules or drawing scrutiny.

## 2. Internal Working Principles: The Six Exposure Layers

Every outbound investigation leaks signals across six distinct layers. Blocking only Layer 1 (IP address) leaves Layers 2–6 wide open:

```mermaid
flowchart TD
    L1["Layer 1: Network & IP (Source IP, ASN, TTL, MTU)"] --> L6["Combined Investigator Fingerprint"]
    L2["Layer 2: DNS & TLS (SNI, Do53 queries, TLS JA3/JA4 ciphers)"] --> L6
    L3["Layer 3: HTTP Protocol (User-Agent, Accept-Language, Referer, Client Hints)"] --> L6
    L4["Layer 4: Client Runtime (Canvas, WebGL, Screen, Timezone, Fonts, WebRTC)"] --> L6
    L5["Layer 5: Account & Social Graph (Login cookies, phone/email recovery, follow graphs)"] --> L6
    L6B["Layer 6: Behavioral / Temporal (Active hours, typing cadence, search terms)"] --> L6
```
*Caption: Six-Layer Digital Attribution Stack (original diagram).*

### Layer-by-Layer Breakdown
1. **Network & IP Layer**: Residential IPs reveal ISP and city; corporate office IPs reveal exact employer via ASN/RDAP; commercial datacenter/VPN exit IPs flag automated/VPN traffic in threat-intelligence feeds.
2. **DNS & TLS Layer**: Even before an HTTP request is sent, plaintext DNS reveals the queried domain (`Do53`), and TLS `ClientHello` exposes the **Server Name Indication (SNI)** hostname plus cipher/extension ordering (**TLS fingerprinting**, e.g., Python `urllib` vs. Chrome vs. `curl` look completely different on the wire).
3. **HTTP Header Layer**: `User-Agent`, `Accept-Language` (e.g., `en-US,en;q=0.9,de;q=0.8`), `Referer` (which can leak your internal wiki URL if clicked from local HTML!), and `Sec-CH-UA-Platform` reveal OS, browser build, and locale.
4. **Browser Runtime Layer**: JavaScript APIs read `Intl.DateTimeFormat().resolvedOptions().timeZone`, screen resolution, installed fonts, WebGL GPU renderer (`Apple M2` vs `llvmpipe` VM!), and WebRTC local/public ICE addresses.
5. **Account & Graph Layer**: Logging into a social platform using a cookie jar shared with a personal session, or creating a research account using a personal phone number/recovery email, creates **deterministic hard linkage** regardless of Tor or VPNs.
6. **Temporal & Behavioral Layer**: Working strictly 09:00–17:00 UTC-5 Monday–Friday, searching unique project codenames, or reusing idiosyncratic phrasing links sessions even across completely separate machines.

## 3. Passive vs. Active Attribution Risks

- **Passive Exposure**: Normal logs generated simply by loading a page (HTTP access logs, CDN analytics, DNS query logs).
- **Interactive / Active Exposure**: Actions that trigger explicit notifications or irreversible state changes on a platform:
  - Viewing a LinkedIn profile while logged in (notifies target unless private mode is set).
  - Triggering a password-reset flow or MFA prompt (sends SMS/email alert to the account owner—**strictly prohibited** in passive OSINT).
  - Sending friend/follow requests or opening an attacker-hosted canary link.

## 4. Practical Commands & Inspection (`Local processing` | `Read-only`)

Inspect what a standard CLI HTTP client (`curl`) sends on the wire compared to a browser by running a local echo server or `curl -v` against localhost (`127.0.0.1`):

```bash
# Label: Local processing | Read-only (assuming local test listener on 127.0.0.1:8000)
# Shows exact outbound HTTP request headers sent by curl
curl -v http://127.0.0.1:8000/ 2>&1 | grep '^>'
```
Illustrative output:
```text
> GET / HTTP/1.1
> Host: 127.0.0.1:8000
> User-Agent: curl/8.5.0
> Accept: */*
```
**Output Interpretation**: Sending `User-Agent: curl/8.5.0` immediately announces automated CLI tooling—many sites serve `403 Forbidden` or CAPTCHAs solely on that header and TLS fingerprint. Setting a fake `User-Agent` string in `curl` without changing TLS `ClientHello` ciphers still leaves a detectable mismatch between HTTP header and TLS stack!

## 5. Common Mistakes, Limitations & Troubleshooting

- **Mistake**: Using a "blank" or hyper-customized browser (e.g., 12 privacy extensions spoofing random User-Agents every minute). Paradoxically, bizarre header combinations make an investigator *more* unique than blending into standard default Tor Browser or standard Firefox configurations.
- **Limitation**: If you must query a platform API with an authenticated developer key, your identity is tied to that API key by design—use authorized organizational accounts and accept that attribution is non-anonymous.

## 6. Ethical & Legal Boundaries

Never impersonate real people, government officials, or target organization employees when creating research identities, and never interact deceptively to elicit private non-public data (`ETHICS.md`).

## 7. Knowledge Check & Certification Alignment

- **GOSI Alignment**: `GOSI-OBJ-02`, `SEC497-S1-01` (Managing attribution across network, HTTP, client, and behavioral layers).
- **Questions**:
  1. Why can changing only `User-Agent` in a Python script fail to disguise an automated scraper from a modern WAF?
  2. How can clicking a hyperlink inside a local HTML report leak your investigative interest via HTTP headers?
- **References**:
  1. curl Manpage (<https://curl.se/docs/manpage.html>, accessed 2026-12-16; HTTP request header mechanics; MIT/curl license).
  2. Tor Browser User Manual (<https://tb-manual.torproject.org/>, accessed 2026-12-16; Uniformity vs. customization in anti-fingerprinting; BSD 3-Clause).

**Next Lesson**: [`02-04`: Browser Architecture and Fingerprinting](02-04-browser-architecture-and-fingerprinting.md)
