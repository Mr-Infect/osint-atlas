# Lesson 08-04: DNS Architecture and Resolution

**Lesson ID:** `08-04` | **Estimated Study Duration:** 95 minutes | **Prerequisites:** `02-06`, `08-02` | **GOSI Alignment:** `GOSI-OBJ-03`, `GOSI-OBJ-05`

## Learning Objectives
1. Trace end-to-end DNS queries across stub resolvers, recursive caches, root servers, TLD registries, and authoritative nameservers.
2. Interpret DNS header flags (`RD`, `RA`, `AA`, `AD`), response codes (`NOERROR`, `NXDOMAIN`, `SERVFAIL`, `REFUSED`), and TTL caching mechanics.
3. Evaluate investigator query-privacy exposure (`cleartext UDP/53` vs `DoH`/`DoT`) and operational isolation safeguards.

---

## 1. Introduction & Hierarchical Namespace
The Domain Name System (`RFC 1034` / `RFC 1035`) translates human-memorable names (`api.portal.example.org.`) into machine-routable records (`A`, `AAAA`, `MX`, `TXT`). Unlike a flat central table, DNS operates as a globally distributed delegation tree rooted at `.` (the trailing dot), descending right-to-left through Top-Level Domains (`.org`), second-level zones (`example.org`), and subdomains (`api.portal.example.org`).

![DNS Resolution and DNSSEC Trust](../assets/dns-resolution-and-dnssec-trust.svg)

## 2. Stub vs. Recursive vs. Authoritative Resolution
- **Stub Resolver**: Lightweight OS client (`/etc/resolv.conf` or OS stub) forwarding a **recursive query** (`RD=1`, *Recursion Desired*) to an upstream cache.
- **Recursive Resolver** (`8.8.8.8`, ISP resolver, or local Unbound): Performs **iterative queries** (`RD=0`) starting at 13 Root Name Server clusters (`a.root-servers.net`..`m.root-servers.net`), following TLD referrals and **glue records** until reaching the authoritative nameserver.
- **Authoritative Name Server**: Holds the zone's canonical master records and sets the **`AA` (`Authoritative Answer`)** flag on direct responses.

> **Why Glue Records Exist (`RFC 1035`):** If `example.org` delegates its authoritative nameservers to `ns1.example.org` (in-bailiwick inside its own zone), resolving `ns1.example.org` would create a circular deadlock unless the parent `.org` TLD also embeds `ns1.example.org`'s IPv4/IPv6 *glue record* in the Additional section!

## 3. Caching, TTL, Negative Caching & Response Codes

| RCODE | Meaning | Investigative Interpretation |
|---|---|---|
| `NOERROR` (0) | Valid zone name; check `ANSWER` count | `ANSWER: 0` + `NOERROR` means **NODATA** (hostname exists for *some* RR type, e.g., `TXT`, just not the requested `A` record!) |
| `NXDOMAIN` (3) | Non-Existent Domain | Neither this name nor any records exist at/below it (triggers negative caching bound by `SOA MINIMUM` TTL) |
| `SERVFAIL` (2) | Server Failure | Broken delegation, unreachable authoritative NS, or **failed DNSSEC signature verification** |
| `REFUSED` (5) | Policy Refusal | Query blocked by ACL or non-authoritative server refusing recursion |

**Negative Caching (`RFC 2308`)** caches `NXDOMAIN`/`NODATA` responses for `min(SOA.TTL, SOA.MINIMUM)`. Consequently, if an organization fixes a dangling DNS record seconds before your test, stale recursive caches around the world continue serving old answers or `NXDOMAIN` until `TTL` expires!

## 4. Direct Trace & Local Fixture Inspection

```bash
# Local processing: validate zone records offline with osint-dns
.venv/bin/osint-dns 08-network-and-infrastructure-osint/datasets/synthetic_infra/dns_records.json --check-ttl

# External network request (authorized / benign public documentation domain only):
# Read-only iterative referral trace from root down to authoritative nameserver
dig +trace example.org A
```

Notice in `dig` outputs how `;; flags: qr rd ra;` (no `aa`) denotes a cached recursive answer, whereas querying the authoritative server directly returns `;; flags: qr aa rd;`.

## 5. OPSEC & Encryption: Cleartext DNS vs. DoT / DoH
Traditional DNS queries travel unencrypted over `UDP/53`, exposing every domain researched to local LAN sniffers and ISP middleboxes (`02-06`). **DNS over TLS (`DoT`, `RFC 7858`, port 853)** and **DNS over HTTPS (`DoH`, `RFC 8484`, port 443)** encrypt the leg between your workstation and your recursive resolver—*not* the leg between the recursive resolver and the target's authoritative server!

## 6. Common Mistakes & Limitations
- **Confusing `NXDOMAIN` with `NODATA`**: Seeing zero `A` answers on `sub.example.org` while overlooking `NOERROR` means `sub.example.org` actually exists (possibly holding `TXT`, `MX`, or deeper sub-levels like `dev.sub.example.org`)!
- **Forgetting Query Leakage**: Typing sensitive target hostnames into a third-party web DNS lookup leaks investigative interest to both the web portal operator and the target authoritative DNS logs if uncached.

## 7. Key Takeaways & References
- `dig +trace` walks delegations from Root -> TLD -> Authoritative independently of local cache state; `SERVFAIL` often signals broken DNSSEC or lame delegations.
- IETF `RFC 1035` ([https://datatracker.ietf.org/doc/html/rfc1035](https://datatracker.ietf.org/doc/html/rfc1035)) & `RFC 2308` Negative Caching ([https://datatracker.ietf.org/doc/html/rfc2308](https://datatracker.ietf.org/doc/html/rfc2308))
- **Next Lesson:** [08-05: DNS Record Types and DNSSEC](08-05-dns-record-types-and-dnssec.md)
