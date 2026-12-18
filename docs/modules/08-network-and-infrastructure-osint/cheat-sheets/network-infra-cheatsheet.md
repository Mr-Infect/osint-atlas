# Module 08 — Network & Infrastructure Cheat Sheet

## 1. Reserved Safe Lab Addressing (Never Targets Live Third Parties)

- **IPv4 Documentation (`RFC 5737`)**: `192.0.2.0/24` (`TEST-NET-1`), `198.51.100.0/24` (`TEST-NET-2`), `203.0.113.0/24` (`TEST-NET-3`)
- **IPv6 Documentation (`RFC 3849`)**: `2001:db8::/32`
- **Private (`RFC 1918` / `RFC 6598`)**: `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`, `100.64.0.0/10` (CGNAT)
- **Reserved Domains (`RFC 2606` / `RFC 6761`)**: `example.com`, `example.org`, `example.net`, `*.example`, `*.test`

## 2. IPv4 CIDR Quick Reference

| Prefix | Subnet Mask | Total Addresses | Usable Hosts (`/31` RFC 3021 excluded) |
|---|---|---|---|
| `/24` | `255.255.255.0` | `256` | `254` |
| `/25` | `255.255.255.128` | `128` | `126` |
| `/26` | `255.255.255.192` | `64` | `62` |
| `/27` | `255.255.255.224` | `32` | `30` |
| `/28` | `255.255.255.240` | `16` | `14` |
| `/29` | `255.255.255.248` | `8` | `6` |
| `/30` | `255.255.255.252` | `4` | `2` |

## 3. Core DNS Record Types

| Record | Purpose | OSINT Analytical Value |
|---|---|---|
| `A` / `AAAA` | IPv4 / IPv6 host mapping | Hosting provider / CDN edge / historical shifts |
| `CNAME` | Canonical alias chain | Third-party SaaS/CDN vendor dependencies (`cname -> cdn`) |
| `MX` | Inbound mail exchangers + priority | Mail provider (`M365`, `Google`, self-hosted) |
| `NS` | Authoritative nameservers | DNS operator / shared registrar parking detection |
| `TXT` | Arbitrary text (`SPF`, `DMARC`, verification) | Vendor domain-verification tokens (`site-verification=...`), mail policy |
| `SOA` | Primary NS, `rname`, serial (`YYYYMMDDnn`), timers | Change cadence & internal primary nameserver clues |
| `PTR` | Reverse IP-to-hostname (`in-addr.arpa`, `ip6.arpa`) | Infrastructure naming conventions (`router`, `pool`, `edge`) |
| `CAA` | Allowed Certificate Authorities | Constrains expected PKI issuers (`letsencrypt.org`, `digicert.com`) |
| `DS` / `DNSKEY` / `RRSIG` | DNSSEC trust delegation, keys, signatures | Cryptographic DNS integrity verification |

## 4. Email Trust Chain Quick Check

1. Read `Received:` headers **BOTTOM to TOP** (oldest trusted recipient hop upward).
2. Identify the boundary between internal/trusted receiving MTA and external untrusted relay IP.
3. Verify `SPF` against SMTP `MAIL FROM` (`Return-Path`), `DKIM` against cryptographic `d=` signature, and `DMARC` alignment comparing both to visible `From:` domain.

## 5. Attribution Confidence Guardrails

- Same IP or shared CDN anycast node alone -> **DO NOT** conclude shared ownership.
- Same TLS SAN across dozens of domains -> verify multi-tenant CDN vs single-org certificate.
- `WHOIS/RDAP` privacy shield or registrar default contacts -> non-attributable (`Unknown`).
