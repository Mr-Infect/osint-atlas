# Module 08 — Authoritative Sources & Technical References

All external URLs verified on `2026-12-17`. Commands requiring live network queries are explicitly tagged `External network request` inside lessons and tool guides; labs execute offline against local synthetic fixtures.

| Organization / Author | Title | URL | Relevant Topic | License / Access |
|---|---|---|---|---|
| IETF (`RFC 1034`, `RFC 1035`) | Domain Names — Concepts and Facilities / Implementation and Specification | https://datatracker.ietf.org/doc/html/rfc1035 | DNS hierarchy, RR types, zone transfers, TTL caching | IETF Trust (Free) |
| IETF (`RFC 4033–4035`) | DNS Security Introduction and Requirements (DNSSEC) | https://datatracker.ietf.org/doc/html/rfc4033 | `RRSIG`, `DNSKEY`, `DS`, NSEC/NSEC3 trust chains | IETF Trust (Free) |
| IETF (`RFC 7482`, `RFC 7483`) | Registration Data Access Protocol (RDAP) Query Format & JSON Responses | https://datatracker.ietf.org/doc/html/rfc7483 | Structured domain/IP/ASN registry JSON | IETF Trust (Free) |
| IETF (`RFC 4271`) | A Border Gateway Protocol 4 (BGP-4) | https://datatracker.ietf.org/doc/html/rfc4271 | Inter-AS path attributes, `AS_PATH`, routing | IETF Trust (Free) |
| IETF (`RFC 6811`) | BGP Prefix Origin Validation (RPKI ROV) | https://datatracker.ietf.org/doc/html/rfc6811 | ROA valid / invalid / not-found prefix validation | IETF Trust (Free) |
| IETF (`RFC 5280`) | Internet X.509 Public Key Infrastructure Certificate and CRL Profile | https://datatracker.ietf.org/doc/html/rfc5280 | X.509 Subject, Issuer, SAN, Basic Constraints | IETF Trust (Free) |
| IETF (`RFC 6962` / `RFC 9162`) | Certificate Transparency | https://datatracker.ietf.org/doc/html/rfc9162 | Append-only Merkle trees, SCTs, public CT monitoring | IETF Trust (Free) |
| IETF (`RFC 5321`, `RFC 5322`) | Simple Mail Transfer Protocol / Internet Message Format | https://datatracker.ietf.org/doc/html/rfc5322 | Email headers, `Received:` hops, `Return-Path`, `From` | IETF Trust (Free) |
| IETF (`RFC 7208`, `RFC 6376`, `RFC 7489`, `RFC 8617`) | SPF, DKIM, DMARC, and ARC Email Authentication Specifications | https://datatracker.ietf.org/doc/html/rfc7489 | Domain alignment, policy evaluation, forwarding integrity | IETF Trust (Free) |
| IETF (`RFC 5737`, `RFC 3849`, `RFC 6761`) | Documentation IPv4/IPv6 Ranges & Special-Use Domain Names | https://datatracker.ietf.org/doc/html/rfc5737 | Non-routable test ranges (`192.0.2.0/24`, `2001:db8::/32`, `.test`, `example.*`) | IETF Trust (Free) |
| OWASP / ProjectDiscovery | Amass, Subfinder, and DNSx Documentation | https://github.com/owasp-amass/amass | Passive/authorized subdomain discovery (`Apache-2.0`, `MIT`) | Open Source |
| RIPE NCC & University of Oregon | RIPEstat Data API, RIPE RIS, and RouteViews Project | https://stat.ripe.net/docs/ | Historical BGP routing, prefix ownership, RIR data | Open Data / Free Research Access |
| OpenSSL Project | OpenSSL Official Documentation (`openssl-x509`, `openssl-s_client`, `openssl-verify`) | https://docs.openssl.org/ | TLS handshakes, PEM parsing, trust chain validation | Apache-2.0 |
| Bob Halley (`dnspython`) & Python Software Foundation | dnspython, `ipaddress`, `email`, and PyCA `cryptography` | https://www.dnspython.org/ | Programmatic DNS, subnetting, MIME, X.509 analysis | ISC / PSF / Apache-2.0 & BSD-3 |
| Sectigo / Shodan / Censys / URLScan / VirusTotal / Wappalyzer | Infrastructure Search & Telemetry Portals | https://crt.sh/ | CT search, internet exposure indexing, URL telemetry | Free Web Tiers / Rate-limited APIs |
