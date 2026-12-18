# Module 08: Network and Infrastructure OSINT Assessment

Total verified original practice questions: **60**.
Run interactively via CLI: `.venv/bin/osint-exam --module 08 --count 10`.

## 1. `M08-Q001` (GOSI-OBJ-02 | beginner)

Which investigation action transmits packets directly to a third-party organization's authoritative DNS nameserver rather than querying an independent third-party archive?

- **A**: Running `dig @ns1.target.example txt` against the target nameserver
- **B**: Querying Certificate Transparency records indexed inside `crt.sh`
- **C**: Reading historical BGP collector tables from University of Oregon `RouteViews`
- **D**: Inspecting a locally archived `.eml` MIME message offline with `osint-eml`

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Sending `dig @ns1.target.example` transmits packets directly to the target's DNS server, logging the investigator's source IP/timing (Direct Network Interaction).

    - **Why B is incorrect**: `crt.sh` searches Sectigo's public CT aggregator without sending traffic to the domain's servers.
    - **Why C is incorrect**: `RouteViews` archives BGP collector routing tables completely independently of target endpoints.
    - **Why D is incorrect**: `osint-eml` runs locally offline with zero external network emissions.

## 2. `M08-Q002` (GOSI-OBJ-01 | beginner)

Why does sharing an IPv4 address (`203.0.113.50`) fail to establish common ownership between two public domains without corroborating evidence?

- **A**: Multi-tenant CDNs, cloud reverse proxies, and shared hosting farms place thousands of unrelated customer domains on identical anycast or load-balancer IPs.
- **B**: IPv4 addresses change automatically inside every browser packet.
- **C**: ICANN assigns a unique dedicated `/24` IPv4 block with every domain registration.
- **D**: TCP ports 80 and 443 cannot serve more than one hostname.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Modern SNI TLS and HTTP `Host` headers let shared CDN/reverse-proxy IPs serve thousands of completely independent organizations concurrently.

    - **Why B is incorrect**: Server destination IPs reflect network hosting topology, not per-packet client randomization.
    - **Why C is incorrect**: Domain registration confers DNS delegation only; IP blocks come separately from RIRs or hosting ISPs.
    - **Why D is incorrect**: Name-based virtual hosting + TLS SNI host thousands of domains cleanly on port 443.

## 3. `M08-Q003` (GOSI-OBJ-02 | beginner)

Which IPv4 blocks are explicitly reserved by `IETF RFC 5737` for safe educational documentation and laboratory fixtures without touching live internet hosts?

- **A**: `192.0.2.0/24`, `198.51.100.0/24`, and `203.0.113.0/24`
- **B**: `1.1.1.0/24` and `8.8.8.0/24`
- **C**: `127.0.0.0/8` only
- **D**: `172.16.0.0/12` exclusively

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    RFC 5737 allocates `TEST-NET-1`, `TEST-NET-2`, and `TEST-NET-3` exclusively for documentation and non-routable examples.

    - **Why B is incorrect**: `1.1.1.0/24` (Cloudflare/APNIC) and `8.8.8.0/24` (Google) are live global public prefixes.
    - **Why C is incorrect**: `127.0.0.0/8` is host loopback (`RFC 1122`), not multi-network documentation allocation.
    - **Why D is incorrect**: `172.16.0.0/12` is RFC 1918 private enterprise LAN space, not RFC 5737 documentation blocks.

## 4. `M08-Q004` (GOSI-OBJ-05 | beginner)

When an external public web server logs an incoming HTTPS connection, why is the client's local Wi-Fi hardware `MAC address` absent from the server's packet capture?

- **A**: Layer-2 Link-Layer headers (Ethernet/802.11 MACs) exist only within each local physical hop and are stripped and rebuilt by every Layer-3 IP router along the path.
- **B**: HTTPS removes Layer-2 headers inside the browser.
- **C**: MAC addresses apply only to IPv6 packets.
- **D**: DNS servers overwrite MAC addresses with `PTR` names.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    IP packets cross router boundaries via Layer-3 addressing while Layer-2 frames change at every local link hop.

    - **Why B is incorrect**: Browser TLS operates at the Transport/Application boundary, unaware of physical Layer-2 encapsulation.
    - **Why C is incorrect**: Both IPv4 and IPv6 travel over Ethernet/Wi-Fi MAC frames on local LANs.
    - **Why D is incorrect**: DNS translates names to IP addresses, not hardware MACs.

## 5. `M08-Q005` (GOSI-OBJ-05 | intermediate)

Why is a completed `TCP` session (`SMTP` or `HTTPS`) fundamentally harder to forge blindly from an arbitrary spoofed source IP than a single stateless `UDP` packet?

- **A**: The TCP 3-way handshake requires the initiator to return the server's unpredictable Initial Sequence Number (`SYN-ACK` -> `ACK`), forcing the client to receive return traffic at the claimed IP.
- **B**: TCP always encrypts source IP headers using AES-256.
- **C**: UDP permits only broadcast addresses.
- **D**: Routers drop UDP packets unless signed with DNSSEC.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Off-path spoofers cannot observe the server's randomized sequence number inside `SYN-ACK`, blocking forged full TCP state progression (though on-path interception or botnets can still proxy traffic).

    - **Why B is incorrect**: IP source addresses remain cleartext in IPv4/IPv6 headers regardless of TCP vs UDP.
    - **Why C is incorrect**: UDP carries routine unicast DNS, QUIC, and VoIP traffic.
    - **Why D is incorrect**: DNSSEC protects DNS payloads, not generic router UDP forwarding.

## 6. `M08-Q006` (GOSI-OBJ-05 | intermediate)

An internal system log displays source address `100.68.12.40` (inside `100.64.0.0/10`). What architecture does this address range indicate?

- **A**: Carrier-Grade NAT (`RFC 6598` Shared Address Space) used internally by ISPs or mobile carriers—externally, hundreds of unrelated subscribers share pooled public exit IPs.
- **B**: An exclusive dedicated government enterprise block.
- **C**: Loopback diagnostic address on localhost only.
- **D**: Multicast video streaming channel.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `100.64.0.0/10` is `RFC 6598` CGNAT space isolating subscriber translation hops before a shared carrier NAT gateway reaches the public internet.

    - **Why B is incorrect**: RFC 6598 serves ISP CGNAT deployments globally rather than exclusive public allocations.
    - **Why C is incorrect**: Loopback occupies `127.0.0.0/8`.
    - **Why D is incorrect**: IPv4 multicast occupies `224.0.0.0/4`.

## 7. `M08-Q007` (GOSI-OBJ-05 | beginner)

For the IPv4 CIDR block `198.51.100.193/26`, what are the exact Network Address, Broadcast Address, and Usable Host Count?

- **A**: Network `198.51.100.192`, Broadcast `198.51.100.255`, `62` usable hosts
- **B**: Network `198.51.100.128`, Broadcast `198.51.100.255`, `126` usable hosts
- **C**: Network `198.51.100.192`, Broadcast `198.51.100.223`, `30` usable hosts
- **D**: Network `198.51.100.0`, Broadcast `198.51.100.255`, `254` usable hosts

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `32 - 26 = 6` host bits -> `2^6 = 64` block size (`62` usable). Multiples of 64 place `193` inside `[192..255]` -> network `.192`, broadcast `.255`.

    - **Why B is incorrect**: 126 hosts belongs to a `/25` (`128`-address block), not `/26`.
    - **Why C is incorrect**: 30 hosts (`[192..223]`) belongs to a `/27`, not `/26`.
    - **Why D is incorrect**: 254 hosts belongs to a full `/24`.

## 8. `M08-Q008` (GOSI-OBJ-05 | intermediate)

Calculate the Broadcast Address and Subnet Mask of `192.0.2.129/28`.

- **A**: Broadcast `192.0.2.143`, Subnet Mask `255.255.255.240`
- **B**: Broadcast `192.0.2.159`, Subnet Mask `255.255.255.224`
- **C**: Broadcast `192.0.2.135`, Subnet Mask `255.255.255.248`
- **D**: Broadcast `192.0.2.255`, Subnet Mask `255.255.255.0`

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `/28` leaves 4 host bits (`16` addresses per block, mask `.240`). `128 + 15 = 143` -> broadcast `192.0.2.143`.

    - **Why B is incorrect**: Block size 32 (`255.255.255.224`) corresponds to `/27`.
    - **Why C is incorrect**: Block size 8 (`255.255.255.248`) corresponds to `/29`.
    - **Why D is incorrect**: `255.255.255.0` corresponds to `/24`.

## 9. `M08-Q009` (GOSI-OBJ-05 | intermediate)

Can the two adjacent allocations `203.0.113.64/26` and `203.0.113.128/26` be aggregated cleanly into a single `/25` route announcement?

- **A**: No—valid `/25` boundaries sit strictly at `.0/25` (`0–127`) and `.128/25` (`128–255`); `.64/26` and `.128/26` span both halves and cannot share a single `/25` bitmask.
- **B**: Yes—any two `/26` ranges anywhere inside a `/24` aggregate into one `/25`.
- **C**: Yes—they combine cleanly into `203.0.113.64/25`.
- **D**: No—CIDR allows route aggregation only on `/8` boundaries.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Binary prefix aggregation requires matching the leftmost 25 bits (`64` has bit 7 = `0`, bit 6 = `1`; `128` has bit 7 = `1`, bit 6 = `0` -> cannot share 25 common bits).

    - **Why B is incorrect**: Only aligned sibling pairs (`0/26 + 64/26` or `128/26 + 192/26`) share a single `/25` prefix.
    - **Why C is incorrect**: `203.0.113.64/25` is an invalid unaligned CIDR network address.
    - **Why D is incorrect**: CIDR aggregates at arbitrary power-of-two bit boundaries (`RFC 4632`).

## 10. `M08-Q010` (GOSI-OBJ-05 | intermediate)

Expand the compressed RFC 3849 IPv6 prefix `2001:db8:a::1f` into canonical full 8-hextet form.

- **A**: `2001:0db8:000a:0000:0000:0000:0000:001f`
- **B**: `2001:0db8:000a:0000:0000:0000:001f`
- **C**: `2001:db80:a000:0000:0000:0000:0000:1f00`
- **D**: `2001:0db8:0000:0000:000a:0000:0000:001f`

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    3 explicit groups (`2001`, `db8`, `a`) + 1 trailing group (`1f`) leaves 4 omitted all-zero hextets inside `::`, giving 8 total 16-bit groups.

    - **Why B is incorrect**: Contains only 7 groups instead of 8 (112 bits).
    - **Why C is incorrect**: Pads omitted *leading* zeros (`0db8`) as trailing zeros (`db80`), altering every numeric value.
    - **Why D is incorrect**: Shifts group `000a` into hextet 5 instead of preserving its position as hextet 3.

## 11. `M08-Q011` (GOSI-OBJ-05 | beginner)

In DNS delegation (`RFC 1034`), why must a parent TLD zone embed an IP **glue record** in the Additional section when `org.example` names its authoritative servers `ns1.org.example`?

- **A**: To prevent a circular lookup deadlock where resolving `ns1.org.example` requires already knowing the IP address of `ns1.org.example`.
- **B**: To encrypt UDP/53 queries automatically.
- **C**: To enforce DMARC rejection policies on outbound mail.
- **D**: To replace `SOA` serial numbers inside child zones.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    In-bailiwick nameservers reside inside the zone they serve; glue `A`/`AAAA` records in parent referrals bootstrap resolution cleanly.

    - **Why B is incorrect**: Standard UDP/53 referrals remain unencrypted even when glue records are present.
    - **Why C is incorrect**: DMARC relies on `TXT` records, not parent DNS delegation glue.
    - **Why D is incorrect**: `SOA` serial numbers reside at the child apex zone regardless of glue.

## 12. `M08-Q012` (GOSI-OBJ-05 | intermediate)

Executing `dig dev.org.example A` returns header `status: NOERROR` and `ANSWER: 0`, whereas `dig nope.org.example A` returns `status: NXDOMAIN`. What critical distinction exists between the two names?

- **A**: `dev.org.example` actually exists in the zone (`NODATA`, e.g., holding `TXT`, `CNAME`, or child subdomains like `v2.dev.org.example`), whereas `NXDOMAIN` means no domain or sub-labels exist at `nope`.
- **B**: `NOERROR` with 0 answers proves a nameserver outage.
- **C**: `NXDOMAIN` proves the hostname owns a valid `MX` record.
- **D**: Both status codes mean identical non-existence.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `RFC 2308` differentiates `NXDOMAIN` (empty tree slot) from `NOERROR/NODATA` (label exists in DNS tree for other RRtypes or sub-hierarchies).

    - **Why B is incorrect**: Server/DNSSEC outages emit `SERVFAIL`, not `NOERROR`.
    - **Why C is incorrect**: `NXDOMAIN` asserts the complete absence of all RRtypes at and below that QNAME.
    - **Why D is incorrect**: Active non-terminal DNS labels (`NODATA`) regularly guide deeper subdomain discovery safely.

## 13. `M08-Q013` (GOSI-OBJ-02 | intermediate)

When an analyst enables DNS over HTTPS (`DoH`, `RFC 8484`) on a research browser, which link of the DNS lookup path becomes encrypted—and what remains observable downstream?

- **A**: Only the stub-to-recursive-resolver leg is encrypted over TLS/HTTPS; iterative queries from the recursive resolver onward to root, TLD, and authoritative nameservers still leave standard DNS logs.
- **B**: Target authoritative nameservers can no longer see what hostname was queried.
- **C**: Every packet from laptop to target nameserver becomes Tor Onion-routed.
- **D**: `DoH` replaces DNSSEC signatures automatically.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    DoH/DoT shield queries from local Wi-Fi/ISP observers between endpoint and resolver, NOT from the upstream authoritative servers when cache misses occur.

    - **Why B is incorrect**: Authoritative servers must read the queried domain in plaintext to look up the zone record.
    - **Why C is incorrect**: DoH connects directly via TLS HTTPS to the chosen recursive resolver unless tunneled over Tor.
    - **Why D is incorrect**: DoH provides transport confidentiality; DNSSEC provides origin cryptographic authenticity.

## 14. `M08-Q014` (GOSI-OBJ-05 | beginner)

Which DNS record type specifies which Certificate Authorities (`CAs`) are authorized to issue TLS certificates for a domain?

- **A**: `CAA` (`RFC 8659`)
- **B**: `SRV` (`RFC 2782`)
- **C**: `PTR` (`RFC 1035`)
- **D**: `MX` (`RFC 1035`)

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Certification Authority Authorization (`CAA`, type 257) constrains permitted CAs (`0 issue "letsencrypt.org"`) globally per `RFC 8659`.

    - **Why B is incorrect**: `SRV` advertises hostname/port endpoints for protocols like SIP or XMPP.
    - **Why C is incorrect**: `PTR` performs reverse IP-to-hostname mapping.
    - **Why D is incorrect**: `MX` designates inbound SMTP mail gateways.

## 15. `M08-Q015` (GOSI-OBJ-05 | intermediate)

Why does an apex domain (`org.example.`) violate DNS protocol rules if configured directly with a `CNAME` record alongside `SOA` and `NS` records?

- **A**: `RFC 1034` prohibits a `CNAME` from coexisting with any other RRtype (`SOA`, `NS`, `MX`) at the exact same owner name; providers emulate apex aliasing dynamically via `ALIAS`/`ANAME` flattening.
- **B**: `CNAME` records only accept IPv6 addresses.
- **C**: `CNAME` records expire permanently after 60 seconds.
- **D**: Browsers refuse `CNAME` resolution above TLD depth 2.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    A `CNAME` delegates *all* RRtypes at that node to the canonical target—breaking zone `NS`/`SOA`/`MX` lookups if placed at the zone apex.

    - **Why B is incorrect**: `CNAME` targets are domain names (`FQDN`), never raw IP addresses.
    - **Why C is incorrect**: `TTL` values are configurable cleanly up to days.
    - **Why D is incorrect**: Subdomain `CNAME` chains resolve routinely across arbitrary domain depths (`app.org.example -> edge.cdn.test`).

## 16. `M08-Q016` (GOSI-OBJ-05 | intermediate)

In DNSSEC validation (`RFC 4033–4035`), how does a validating resolver link trust from the `.example` parent TLD down to the child `org.example` `DNSKEY`?

- **A**: The parent zone publishes a cryptographic `DS` (`Delegation Signer`) hash matching the child's Key Signing Key (`KSK`), signed by the parent's `RRSIG`.
- **B**: The child emails its private `ZSK` inside an `MX` banner.
- **C**: The browser verifies the `SOA` serial integer matches UTC Unix time.
- **D**: `TXT` SPF records sign child `A` addresses.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `DS` hashes bind parent delegation securely to the child `KSK`, enabling an unbroken validation chain up to the root zone.

    - **Why B is incorrect**: Private signing keys never leave authoritative signing custody.
    - **Why C is incorrect**: `SOA` serials track zone edits without cryptographic verification.
    - **Why D is incorrect**: SPF authorizes mail relays and performs zero DNSSEC validation.

## 17. `M08-Q017` (GOSI-OBJ-05 | intermediate)

During a `PTR` reverse DNS check, why should an investigator verify Forward-Confirmed Reverse DNS (`FCrDNS`) rather than blindly trusting a returned hostname?

- **A**: Any IP block lessee can configure an uncorroborated arbitrary `PTR` string (`trusted-bank.example`); resolving that `PTR` forward (`A`/`AAAA`) confirms bidirectional operator consistency.
- **B**: `PTR` records require paid EV TLS certificates.
- **C**: IPv4 `in-addr.arpa` ignores `/24` boundaries.
- **D**: `FCrDNS` decrypts DNS over TLS payloads.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Symmetric forward+reverse resolution ensures the domain owner actually acknowledges mapping back to the IP holder's reverse delegation.

    - **Why B is incorrect**: Reverse DNS requires zero TLS certificates.
    - **Why C is incorrect**: Standard IPv4 `in-addr.arpa` delegates cleanly per octet (`/8`, `/16`, `/24`) and uses `RFC 2317` classless delegation below `/24`.
    - **Why D is incorrect**: FCrDNS tests logical mapping symmetry, not TLS encryption.

## 18. `M08-Q018` (GOSI-OBJ-05 | beginner)

Where do **Passive DNS (`pDNS`)** sensors capture historical DNS resource records without compromising individual end-user privacy?

- **A**: Above recursive resolvers—recording only cache-miss iterative answers returned by authoritative servers without logging originating client stub IPs.
- **B**: Inside client browser password managers.
- **C**: By sending continuous dictionary queries to target nameservers every minute.
- **D**: By parsing user emails in IMAP inboxes.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Positioning pDNS sensors *between* recursive resolvers and external authoritative servers strips user PII while building accurate `first_seen`/`last_seen` historical maps passively.

    - **Why B is incorrect**: Client browsers store no global passive DNS sensor feeds.
    - **Why C is incorrect**: Dictionary probing is active brute-force discovery, the opposite of passive pDNS observation.
    - **Why D is incorrect**: pDNS inspects DNS protocol packets, not IMAP email folders.

## 19. `M08-Q019` (GOSI-OBJ-05 | advanced)

Passive DNS (`LAB-08-03`) shows `legacy-campaign.test` resolved to `192.0.2.88` from `2023-03` to `2024-06`, while `cafe-bakery.test` resolved to `192.0.2.88` starting `2026-08`. Which conclusion is sound?

- **A**: With a 26-month gap and zero concurrent resolution overlap on a VPS IP, treat them as independent unrelated tenants due to normal IP recycling unless stronger non-IP proof emerges.
- **B**: Confirm high confidence that the same actor controls both sites across three years.
- **C**: Assume `192.0.2.88` must be a private home router.
- **D**: Declare `pDNS` permanently corrupted.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Cloud/VPS IPv4 leases reassign cleanly across completely different customers over months; temporal overlap is essential before attributing shared IP usage.

    - **Why B is incorrect**: Non-overlapping VPS IP reuse produces classic false attribution errors.
    - **Why C is incorrect**: Home routers rarely host multi-year authoritative DNS `A` campaign websites across separate domains cleanly; VPS/hosting churn is standard.
    - **Why D is incorrect**: Accurate historical logging actually saved the analyst from merging two unrelated eras!

## 20. `M08-Q020` (GOSI-OBJ-05 | intermediate)

Why does passive DNS showing zero `last_seen` hits for a niche rural domain NOT guarantee the domain was dormant?

- **A**: Passive DNS coverage suffers regional sensor bias; if users in a sensor's network region never queried that niche domain, cache misses never cross that sensor.
- **B**: Recursive resolvers drop traffic for rural domains.
- **C**: Authoritative nameservers hide `.rural` domains from UDP/53.
- **D**: Passive DNS omits `A` records completely.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Absence of pDNS observations reflects lack of sensor visibility (`dark spots`), not guaranteed inactivity.

    - **Why B is incorrect**: DNS routes globally regardless of regional popularity.
    - **Why C is incorrect**: Authoritative zones answer all valid queries cleanly.
    - **Why D is incorrect**: `A` records are among the most densely recorded pDNS RRtypes.

## 21. `M08-Q021` (GOSI-OBJ-05 | beginner)

What technical advantages drove IETF `RDAP` (`RFC 7480–7484`) to replace legacy port-43 `WHOIS` (`RFC 3912`)?

- **A**: HTTPS transport encryption, standardized JSON schemas (`events`, `status`, `entities`), IANA bootstrap referrals, UTF-8 support, and explicit privacy-redaction notices.
- **B**: RDAP grants anonymous unlogged administrator write access to domain zones.
- **C**: RDAP exposes private unredacted GDPR passwords directly.
- **D**: WHOIS could not resolve `.com` domains.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    RDAP standardizes machine-readable JSON responses over TLS/HTTPS with HTTP status semantics and tiered privacy signaling.

    - **Why B is incorrect**: RDAP is a strictly read-only lookup specification.
    - **Why C is incorrect**: RDAP enforces stricter GDPR redaction notices and standardized tiered access rather than leaking credentials.
    - **Why D is incorrect**: Verisign's legacy port-43 WHOIS served `.com` for decades despite brittle plaintext parsing.

## 22. `M08-Q022` (GOSI-OBJ-05 | intermediate)

A recently registered lookalike domain `ORG-ALERTS-PORTAL.TEST` shows EPP status `server hold` in `osint-rdap`. How does `server hold` affect live DNS resolution?

- **A**: The TLD registry has suspended the domain (`NS` records omitted from the parent TLD zone), frequently following abuse/phishing takedown, billing hold, or compliance verification failure.
- **B**: The domain owner is preventing unauthorized registrar transfer safely (`normal lock`).
- **C**: The domain has upgraded automatically to DNSSEC.
- **D**: The domain now routes exclusively over Tor.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `serverHold` removes active delegation from the TLD zone—critical evidence that a domain was neutralized or frozen by registry operators (unlike routine `clientTransferProhibited` locks).

    - **Why B is incorrect**: Transfer locking uses `clientTransferProhibited` without interrupting live DNS.
    - **Why C is incorrect**: DNSSEC uses `DS` delegation keys, unrelated to `serverHold`.
    - **Why D is incorrect**: `serverHold` suspends public DNS delegation rather than enabling Tor.

## 23. `M08-Q023` (GOSI-OBJ-05 | intermediate)

Two domains return identical registrant organization string `'Domains By Proxy / REDACTED FOR PRIVACY'` in RDAP JSON. What attribution weight does this shared string carry?

- **A**: Zero—millions of unrelated registrants default to the same registrar privacy proxy or standard GDPR redaction placeholder.
- **B**: High confidence—same proxy organization proves common beneficial ownership.
- **C**: It proves both domains expired last week.
- **D**: It confirms shared backend cloud buckets.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    GDPR redaction and privacy shields serve massive unrelated customer populations through identical placeholder strings.

    - **Why B is incorrect**: Shared registrar privacy/redaction labels are non-diagnostic high-base-rate noise.
    - **Why C is incorrect**: Expiration state sits inside `events` and `status`, not redaction placeholders.
    - **Why D is incorrect**: Privacy proxies hide registrant identity without dictating cloud storage.

## 24. `M08-Q024` (GOSI-OBJ-05 | beginner)

Which five Regional Internet Registries (`RIRs`) manage IPv4/IPv6 number prefixes and ASNs worldwide under IANA?

- **A**: `ARIN`, `RIPE NCC`, `APNIC`, `LACNIC`, and `AFRINIC`
- **B**: `ICANN`, `Verisign`, `NIST`, `IETF`, and `W3C`
- **C**: `Cloudflare`, `AWS`, `Azure`, `Google`, and `Akamai`
- **D**: `Root`, `.com`, `.org`, `.net`, and `.gov`

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    ARIN (North America), RIPE NCC (Europe/Middle East/Central Asia), APNIC (Asia-Pacific), LACNIC (Latin America/Caribbean), and AFRINIC (Africa) administer global IP/ASN space.

    - **Why B is incorrect**: Those manage domain policy, protocol standards, or US federal frameworks—not regional IP blocks.
    - **Why C is incorrect**: Hyperscalers and CDNs are commercial network operators leasing/receiving space from RIRs.
    - **Why D is incorrect**: Those describe DNS Root and Top-Level Domain namespaces.

## 25. `M08-Q025` (GOSI-OBJ-05 | intermediate)

An RIR RDAP lookup for `198.51.100.15` returns two overlapping network objects: a `/24 DIRECT ALLOCATION` registered to `Doc ISP Backbone` and a `/26 REASSIGNED` customer record (`198.51.100.0–63`) for `Civic Monitoring Org Example`. Why must an analyst inspect the `/26 REASSIGNED` object?

- **A**: The broad `/24` marks only the upstream telecom ISP allocation; the more-specific `/26 REASSIGNED` (`SWIP`/`inetnum`) identifies the downstream entity actually assigned that IP sub-range.
- **B**: RIR `/24` parent records are always fabricated.
- **C**: ISP allocations ignore subnet boundaries.
- **D**: `REASSIGNED` records expose private residential Wi-Fi passwords.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Longest-prefix matching applies to RIR registries too: customer sub-assignments refine broad ISP allocations accurately when present.

    - **Why B is incorrect**: Parent ISP `DIRECT ALLOCATION` entries are authentic top-level telecom assignments.
    - **Why C is incorrect**: Both allocations follow strict CIDR boundaries cleanly.
    - **Why D is incorrect**: RIR objects store administrative contact/organization metadata only.

## 26. `M08-Q026` (GOSI-OBJ-05 | intermediate)

Why does an ARIN RIR record showing a postal address in Ashburn, Virginia for `198.51.100.0/24` NOT prove a server using `198.51.100.10` sits physically inside Virginia?

- **A**: Organizations announce RIR-registered prefixes globally across Anycast PoPs or remote overseas data centers, so RIR records reflect corporate administrative custody rather than server GPS.
- **B**: ARIN records apply only to Virginia.
- **C**: IP geolocation databases always ignore Virginia.
- **D**: Anycast operates only on UDP/53.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Portable PI/PA prefixes and anycast routing mean RIR headquarters contacts regularly differ by thousands of kilometers from physical blade chassis.

    - **Why B is incorrect**: ARIN serves all of North America plus parts of the Caribbean.
    - **Why C is incorrect**: MaxMind/Commercial DBs often fall back mistakenly to HQ cities too unless latency measurements adjust them.
    - **Why D is incorrect**: Anycast routes HTTP, TLS, DNS, and CDN traffic seamlessly.

## 27. `M08-Q027` (GOSI-OBJ-05 | beginner)

In a BGP collector table showing `Prefix: 198.51.100.0/25`, `AS_PATH: [64510, 64512, 64520, 64520]`, which ASN is the Originator and why does `64520` appear twice at the end?

- **A**: Rightmost `AS64520` is the Origin ASN; repeating itself (`prepending`) artificially lengthens the `AS_PATH` to steer inbound traffic away from a secondary link.
- **B**: `AS64510` is the Origin ASN and `64520` indicates a routing loop.
- **C**: Repeated ASNs double BGP packet bandwidth.
- **D**: Prepending triggers automatic RPKI `invalid_asn` rejection.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Reading BGP `AS_PATH` left-to-right ends at the Origin ASN; legitimate operators deliberately prepend their own ASN to bias inbound path selection.

    - **Why B is incorrect**: Leftmost `AS64510` is the collector/observing peer adjacent to the path; intentional self-prepending at the right is normal, unlike non-contiguous loops.
    - **Why C is incorrect**: Prepending modifies path preference weight rather than circuit throughput.
    - **Why D is incorrect**: RPKI ROV checks only unique origin ASN vs ROA, unaffected by origin self-prepending.

## 28. `M08-Q028` (GOSI-OBJ-05 | intermediate)

An active RPKI ROA authorizes `AS64520` to announce `198.51.100.0/24` with `max_length: 24`. How does `osint-asn bgp` (`RFC 6811`) classify an announcement for `198.51.100.0/25` from `AS64520`, and one for `198.51.100.128/25` from `AS64599`?

- **A**: `198.51.100.0/25` (`AS64520`) -> `invalid_length`; `198.51.100.128/25` (`AS64599`) -> `invalid_asn`
- **B**: Both are `valid` because `/25` fits inside `/24`.
- **C**: Both are `not_found`.
- **D**: `AS64520` is `invalid_asn` and `AS64599` is `valid`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `prefixlen 25 > max_length 24` makes the owner's own more-specific `/25` `invalid_length`, while `AS64599 != AS64520` triggers `invalid_asn`.

    - **Why B is incorrect**: Strict `max_length: 24` rejects `/25` de-aggregation even when announced by the authorized ASN.
    - **Why C is incorrect**: Both fall under the covering `198.51.100.0/24` ROA, preventing `not_found` status.
    - **Why D is incorrect**: `AS64599` lacks authorization under the ROA completely.

## 29. `M08-Q029` (GOSI-OBJ-05 | advanced)

What distinguishes a BGP **Route Leak (`RFC 7908`)** from an **Origin Hijack**, and why do standard `ROAs` fail to block route leaks?

- **A**: A route leak violates valley-free business policy by re-exporting routes from one provider/peer into another while keeping the legitimate Origin ASN intact—passing origin-only RPKI ROA validation cleanly.
- **B**: Route leaks alter DNS `MX` priorities inside recursive caches.
- **C**: Origin hijacks occur exclusively on IPv6 networks.
- **D**: RPKI ROAs cryptographically sign every intermediate transit hop in `AS_PATH`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    RPKI ROAs bind prefixes strictly to the rightmost Origin ASN (`RFC 6811`), leaving commercial transit-hop policy enforcement (`valley-free`) to filtering/ASPA.

    - **Why B is incorrect**: BGP operates at Layer-3 routing, separate from DNS application records.
    - **Why C is incorrect**: IPv4 BGP hijacks and leaks occur regularly on IPv4 prefixes too.
    - **Why D is incorrect**: ROAs validate origin only; full path authentication requires extensions like BGPsec/ASPA.

## 30. `M08-Q030` (GOSI-OBJ-05 | intermediate)

When performing passive network traffic capture over TLS 1.3 vs TLS 1.2 (`RFC 8446`), what change affects offline passive certificate inspection?

- **A**: TLS 1.3 encrypts the `Server Certificate` handshake message directly after `ServerHello`, meaning passive wire captures observe only cleartext ClientHello `SNI` (unless `ECH` encrypts that too) rather than the leaf X.509 certificate.
- **B**: TLS 1.3 eliminates X.509 certificates entirely.
- **C**: TLS 1.2 encrypts `SNI` hostnames in ClientHello.
- **D**: TLS 1.3 sends private server RSA keys in cleartext.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Encrypting TLS 1.3 certificate messages makes public CT logs (`crt.sh`) or active TLS client connections essential for reading leaf certificate metadata.

    - **Why B is incorrect**: TLS 1.3 still uses standard X.509 certificate chains—simply inside the encrypted handshake segment.
    - **Why C is incorrect**: Standard TLS 1.2 leaves `SNI` cleartext in `ClientHello`.
    - **Why D is incorrect**: Server private keys are never transmitted in any valid TLS version.

## 31. `M08-Q031` (GOSI-OBJ-05 | beginner)

In modern X.509 TLS validation (`RFC 6125`), which certificate field governs hostname matching when a browser connects to `staging-api.org.example`?

- **A**: `Subject Alternative Name` (`SAN` DNS extension)
- **B**: `Common Name` (`CN`) inside Subject DN exclusively
- **C**: `Issuer` Organizational Unit (`OU`)
- **D**: `Basic Constraints: CA:FALSE`

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Modern TLS clients ignore legacy `CN=` values and match strictly against `Subject Alternative Name` entries.

    - **Why B is incorrect**: Browsers deprecated `CN`-only matching years ago in favor of explicit `SAN` extensions.
    - **Why C is incorrect**: Issuer metadata identifies the signing CA, not target hostnames.
    - **Why D is incorrect**: `Basic Constraints` distinguishes CA signers from leaf end-entity certs.

## 32. `M08-Q032` (GOSI-OBJ-05 | intermediate)

A newly observed lookalike website `org-support-login.test` serves a green-padlock valid Domain Validated (`DV`) certificate issued by a public automated CA (`ACME`). What does that valid TLS certificate prove?

- **A**: Only that someone controlling `org-support-login.test`'s DNS or HTTP response completed an automated domain-control challenge—zero proof of corporate legitimacy or safe intent.
- **B**: An auditor physically verified government incorporation documents for the website owner.
- **C**: DMARC is configured as `p=reject` on `org.example`.
- **D**: The hosting server cannot reside on a cloud VPS.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Automated DV certificates prove control over a lookalike domain name only—not organizational identity (`OV/EV`) or trustworthy behavior.

    - **Why B is incorrect**: DV validation requires zero business registration or human document vetting.
    - **Why C is incorrect**: TLS certificates and SMTP DMARC records are independent mechanisms.
    - **Why D is incorrect**: Automated ACME DV scripts run seamlessly on any VPS or container.

## 33. `M08-Q033` (GOSI-OBJ-05 | intermediate)

Why does `openssl s_client -connect 203.0.113.50:443` sometimes return an unexpected default error or wrong site certificate unless `-servername portal.org.example` is added?

- **A**: Without `-servername`, `ClientHello` omits the TLS **Server Name Indication (`SNI`)**, preventing multi-tenant proxies from selecting the virtual host's specific certificate.
- **B**: OpenSSL disables SHA-256 verification without `-servername`.
- **C**: `-servername` skips certificate expiration checking.
- **D**: OpenSSL queries DNS root servers automatically only when `-servername` is present.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Multi-tenant webservers and CDNs rely on cleartext `SNI` to route TLS handshakes to the intended domain's certificate bundle.

    - **Why B is incorrect**: Cryptographic hashing runs normally regardless of SNI selection.
    - **Why C is incorrect**: `s_client` displays validity dates independently of SNI.
    - **Why D is incorrect**: `-connect` specifies the exact IP:port already without DNS resolution.

## 34. `M08-Q034` (GOSI-OBJ-05 | beginner)

In Certificate Transparency (`CT`, `RFC 6962` / `RFC 9162`), why do Merkle trees prepend `0x00` to leaf bytes and `0x01` to concatenated interior child hashes?

- **A**: Domain separation prevents second-preimage ambiguity between leaf node digests and interior tree node digests (`RFC 6962 Section 2.1`).
- **B**: It compresses X.509 certificates by 50%.
- **C**: It denotes IPv4 vs IPv6 certificates.
- **D**: It bypasses CA `CAA` restrictions.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Explicit `0x00` leaf vs `0x01` interior node prefixing guarantees attackers cannot collide an internal node hash structure with a synthetic certificate leaf.

    - **Why B is incorrect**: SHA-256 hashes produce fixed 32-byte digests with zero compression role.
    - **Why C is incorrect**: Prefix bytes govern Merkle tree level separation, not IP versions.
    - **Why D is incorrect**: CT logging is independent of CA `CAA` DNS policy checks.

## 35. `M08-Q035` (GOSI-OBJ-05 | intermediate)

Inspecting `ct_logs.json` (`LAB-08-06`), why do two CT rows share exact serial number `1001A` and SAN list `[portal.org.example, staging-api.org.example]` on `2026-10-01`?

- **A**: One entry logs the **precertificate** (containing the CT poison extension submitted to obtain `SCT`s prior to final signing) and the second logs the final signed **leaf certificate**; deduplicate by `(issuer, serial)`.
- **B**: The organization accidentally purchased twice as many webservers.
- **C**: One row must be malicious tampering.
- **D**: Pre-certificates only exist for expired domains.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Standard CA issuance embeds SCTs into final certificates by first logging a precertificate, producing paired CT rows with one `(issuer, serial)` identity.

    - **Why B is incorrect**: Paired precert/leaf logs reflect normal TLS issuance mechanics for one single deployment.
    - **Why C is incorrect**: Matching serial pairs are standard CA workflow behavior.
    - **Why D is incorrect**: Active modern ACME certificates routinely log both precert and leaf.

## 36. `M08-Q036` (GOSI-OBJ-05 | intermediate)

A CT certificate (`serial 9988F`, `Edge CDN Public CA`) lists `portal.org.example`, `cafe-bakery.test`, `city-library.test`, and three other domains inside `SAN`. What does `osint-ct` report?

- **A**: A multi-tenant SAN warning instructing analysts NOT to infer shared corporate ownership across unrelated apex domains.
- **B**: Definitive evidence that `portal.org.example` acquired the local bakery and ferry service.
- **C**: An `Invalid_ASN` BGP alert.
- **D**: Automatic DNS `TXT` record deletion.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Cloudflare/Fastly/Edge CDNs aggregate dozens of unrelated free-tier or enterprise customers onto shared SAN certificates.

    - **Why B is incorrect**: Co-hosting on a shared CDN SAN proves use of the same CDN provider, zero ownership tie.
    - **Why C is incorrect**: SAN counts belong to X.509 PKI, not BGP route origin validation.
    - **Why D is incorrect**: CT logging never touches DNS TXT zone records.

## 37. `M08-Q037` (GOSI-OBJ-05 | intermediate)

Why does issuing a single wildcard TLS certificate (`*.org.example`) reduce visibility during passive CT log subdomain discovery?

- **A**: Individual hostnames (`vpn.org.example`, `dev.org.example`) served under `*.org.example` never appear explicitly inside public CT certificate SAN lists.
- **B**: Wildcard certificates are exempt from CT Merkle tree logging.
- **C**: Wildcards block `dig A` lookups on subdomains.
- **D**: Wildcard certificates strip all `TXT` records.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    CAs log only the string `*.org.example` into CT, keeping specific internal host labels invisible inside CT until surfaced via passive DNS, HTML links, or authorized scope probes.

    - **Why B is incorrect**: Publicly trusted wildcard certs are fully logged into CT; they simply reveal `*.domain` rather than specific prefixes.
    - **Why C is incorrect**: TLS wildcards affect PKI presentation only, not DNS resolution.
    - **Why D is incorrect**: TLS certs operate independently of DNS TXT policies.

## 38. `M08-Q038` (GOSI-OBJ-05 | intermediate)

Before running a scoped authorized DNS validation (`dnsx`) over 2,000 candidate subdomain strings, why must the analyst query two random nonexistent strings (such as `8f3c91a2e4.org.example`) first?

- **A**: To establish whether a wildcard DNS record (`*.org.example`) catches every unmatched name and returns synthetic baseline IPs that must be filtered out of valid inventory.
- **B**: To warm up the target firewall into disabling rate limits.
- **C**: To force ICANN to publish private RDAP fields.
- **D**: To compute SHA-256 hashes of `MX` gateways.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Wildcard zones reply cleanly to random probes; capturing that baseline prevents reporting thousands of false positive nonexistent subdomains.

    - **Why B is incorrect**: Wildcard checks protect output quality; they never bypass rate limiting.
    - **Why C is incorrect**: RDAP registries operate independently of DNS zone queries.
    - **Why D is incorrect**: Baseline probes detect wildcard DNS resolution, not SHA-256 mail digests.

## 39. `M08-Q039` (GOSI-OBJ-05 | intermediate)

In `LAB-08-02`, `status.org.example` resolves as a `CNAME` to `org-status.saas-vendor.test` where the external target returns `NXDOMAIN` (`target_nxdomain: true`). What defensive remediation step applies immediately?

- **A**: Report the dangling `CNAME` to `org.example`'s administrators for immediate DNS zone deletion so an external actor cannot claim the lapsed SaaS tenant (`subdomain takeover` risk).
- **B**: Register `org-status` on the SaaS vendor yourself without permission to prove risk.
- **C**: Delete `MX` and `SOA` records from `org.example`.
- **D**: Lower the `CNAME` TTL to 1 second.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Ethical defensive OSINT documents dangling `CNAME` evidence cleanly for internal deletion rather than claiming third-party tenants or publishing live exploits.

    - **Why B is incorrect**: Claiming unclaimed third-party SaaS names without explicit test authorization risks unauthorized hijacking.
    - **Why C is incorrect**: Deleting apex `SOA`/`MX` breaks core domain routing and inbound email.
    - **Why D is incorrect**: Lowering TTL preserves the dangling takeover vulnerability.

## 40. `M08-Q040` (GOSI-OBJ-05 | beginner)

Why does observing `Server: nginx/1.24.0` inside an HTTP response header fail to establish that the host lacks recent security patches on Debian or Ubuntu?

- **A**: Enterprise Linux distributions backport CVE security fixes into older package version strings (`1.24.0`) without incrementing the base upstream banner version, plus reverse proxies often rewrite `Server` headers.
- **B**: `nginx` strips minor patches only on Tuesdays.
- **C**: HTTP/1.1 forbids minor patch numbers in headers.
- **D**: TLS certificates hide HTTP headers inside `dnsx`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    OS package maintainers retain ABI/version numbers while backporting patches; banner-only vulnerability claims produce rampant false positives unless confirmed directly via authenticated patch audits.

    - **Why B is incorrect**: Package backporting is standard LTS Linux maintenance practice continuously.
    - **Why C is incorrect**: Any valid `product/version` token is permitted by `RFC 9110`.
    - **Why D is incorrect**: TLS protects transport; decrypted HTTP responses reveal raw server banners intact.

## 41. `M08-Q041` (GOSI-OBJ-05 | intermediate)

Which HTTP response header routinely discloses permitted script sources, third-party API hosts, and embedded analytics endpoints safely from cached scans without querying internal APIs?

- **A**: `Content-Security-Policy` (`CSP`)
- **B**: `Content-Length`
- **C**: `Accept-Ranges`
- **D**: `Connection: keep-alive`

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `Content-Security-Policy` explicitly enumerates allowed external CDN, script, font, and `connect-src` origins for browser enforcement.

    - **Why B is incorrect**: `Content-Length` specifies response body byte size only.
    - **Why C is incorrect**: `Accept-Ranges` advertises HTTP byte-range downloads.
    - **Why D is incorrect**: `Connection` controls TCP persistence only.

## 42. `M08-Q042` (GOSI-OBJ-02 | intermediate)

What critical operational security mistake occurs if an analyst submits an unredacted internal portal URL containing a password-reset or secret query token directly into a public `URLScan.io` scan?

- **A**: Public URLScan submissions execute live fetches from external workers AND publish full URLs, query tokens, DOM HTML, and screenshots globally for anyone to search.
- **B**: URLScan refuses to scan `HTTPS` endpoints.
- **C**: Public scans strip query strings locally before uploading.
- **D**: Submitting a URL resets DNS `SOA` records.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Public scanning portals become searchable intelligence archives worldwide; never submit sensitive URLs or private case links publicly (`08-13` / URLScan guide).

    - **Why B is incorrect**: URLScan routinely scans HTTPS web pages.
    - **Why C is incorrect**: Requested URL strings remain visible inside public scan metadata unless submitted under explicit private Enterprise visibility.
    - **Why D is incorrect**: Web crawlers cannot modify authoritative DNS zone `SOA` state.

## 43. `M08-Q043` (GOSI-OBJ-05 | beginner)

When inspecting `.eml` `Received:` headers to trace actual SMTP delivery sequence, in what order must the investigator read them and where does header trustworthiness stop?

- **A**: Read **bottom-to-top** (each MTA prepends at the top); trust stops below the earliest hop written by your own controlled receiving MTA boundary.
- **B**: Read **top-to-bottom**; every `Received:` line is cryptographically signed by ICANN.
- **C**: Read alphabetically by hostname.
- **D**: Trust only `10.x.x.x` private hops at the bottom.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Top headers are appended last by known trusted receiving servers; hops appearing lower (earlier) than external entry could have been crafted prior to handoff.

    - **Why B is incorrect**: Top-to-bottom reverses chronological flow and ICANN never signs SMTP `Received:` lines.
    - **Why C is incorrect**: Alphabetical sorting destroys physical hop order.
    - **Why D is incorrect**: Lowest untrusted private hops (`10.99.99.5` in `LAB-08-07`) are trivially injectable before delivery.

## 44. `M08-Q044` (GOSI-OBJ-05 | intermediate)

In `notice_impersonation.eml` (`LAB-08-07`), `Authentication-Results` reports `spf=pass` (`smtp.mailfrom=notice-alerts.test`) and `dkim=pass` (`header.d=notice-alerts.test`), yet the visible header claims `From: compliance@org.example`. Why does DMARC fail (`dmarc=fail`)?

- **A**: Neither the envelope `Return-Path` domain nor the `DKIM` signing `d=` domain aligns with the visible `RFC 5322.From` domain (`org.example`), violating `RFC 7489` identifier alignment.
- **B**: `SPF` ignores IPv4 blocks inside `TXT` records.
- **C**: `DKIM` fails automatically whenever `Reply-To` differs.
- **D**: `DMARC` requires `SPF` and `DKIM` to use identical IP addresses.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    An actor owning `notice-alerts.test` can pass SPF and DKIM trivially for *their own domain*, so DMARC enforces alignment specifically against what users see in `From:`!

    - **Why B is incorrect**: SPF evaluated `notice-alerts.test`'s `TXT` policy cleanly (`pass`).
    - **Why C is incorrect**: Cryptographic `DKIM` checks `h=` signed headers intact regardless of unrelated domain mismatch—alignment is DMARC's job.
    - **Why D is incorrect**: DMARC aligns *domain identifiers*, requiring either SPF OR DKIM alignment cleanly.

## 45. `M08-Q045` (GOSI-OBJ-05 | intermediate)

A partner email forwarded through a discussion list (`legitimate_forwarded.eml`) records `spf=softfail` at the final inbox, yet `dkim=pass` (`d=civic-partner.example`) and `arc=pass`. How does the receiving MTA evaluate DMARC?

- **A**: `DMARC=pass`—forwarding predictably breaks IP-based `SPF` (`Return-Path` vs list IP), while aligned cryptographic `DKIM` (and `ARC`) survives intact.
- **B**: `DMARC=fail`—`SPF` takes absolute precedence over `DKIM`.
- **C**: `DKIM` becomes void whenever `ARC` appears.
- **D**: Forwarding automatically alters the `From:` address to the forwarder.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    DMARC passes if *either* SPF OR DKIM passes *with alignment*; surviving DKIM (assisted by `ARC` when lists edit footers) preserves authentic forwarded mail cleanly.

    - **Why B is incorrect**: DMARC uses logical OR across aligned SPF and aligned DKIM.
    - **Why C is incorrect**: `ARC` supplements forwarders by preserving upstream validation seals without invalidating DKIM.
    - **Why D is incorrect**: Forwarders normally preserve the original author `From:` header (or lose DMARC if rewritten).

## 46. `M08-Q046` (GOSI-OBJ-05 | advanced)

Parsing raw `Received:` timestamps bottom-to-top reveals Hop 1 (`from forged.local [10.99.99.5]`) reads `16:00:00 +0000` while Hop 2 (`by mx-in.org.example`) reads `14:05:05 +0000` (nearly two hours *earlier*). What does this anomaly indicate?

- **A**: Hop 1 either carries severe clock misconfiguration or was injected artificially by the external sender (`192.0.2.77`) prior to touching the trusted receiving boundary `mx-in.org.example`.
- **B**: Faster-than-light network routing occurred between LAN switches.
- **C**: Email bodies were compressed cleanly with gzip.
- **D**: `mx-in.org.example` corrupted the DKIM public key.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Backward chronological jumps below the receiving trust boundary commonly mark pre-crafted dummy headers inserted to confuse analysts (`osint-eml` clock jump detection).

    - **Why B is incorrect**: Physical causality prohibits true later deliveries carrying earlier accurate UTC times.
    - **Why C is incorrect**: MIME compression leaves `Received:` header timestamps untouched.
    - **Why D is incorrect**: Inbound edge MTAs prepend timestamps without editing upstream DKIM DNS keys.

## 47. `M08-Q047` (GOSI-OBJ-05 | beginner)

Why should an OSINT analyst inspecting a suspicious `.eml` file extract MIME headers using `osint-eml` (or a plain text viewer) rather than opening the file directly inside a web browser or full email GUI?

- **A**: HTML email viewers may auto-execute scripts or load remote tracking pixels (`02-10`), leaking investigator IP/user-agent back to the sender.
- **B**: Browsers refuse to render ISO-8601 UTC timestamps.
- **C**: Email clients delete `DKIM-Signature` fields automatically on open.
- **D**: Text editors repair spoofed `SPF` policies.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Offline pure-text MIME parsing preserves evidence integrity and guarantees zero remote beacon/canary requests trigger during triage.

    - **Why B is incorrect**: HTML display limitations are unrelated to remote tracking pixels.
    - **Why C is incorrect**: Standard viewers preserve disk files unless re-exported cleanly.
    - **Why D is incorrect**: SPF resides in authoritative DNS, unaltered by client readers.

## 48. `M08-Q048` (GOSI-OBJ-05 | intermediate)

When an authorized external attack-surface inventory encounters `portal.org.example` fronted by a third-party `Anycast CDN`, how should `203.0.113.50` be modeled inside the organization's risk and attribution graph?

- **A**: Classify `203.0.113.50` as `shared_cdn_edge` (supernode) so asset teams do not treat vendor edge nodes as owned rack hardware and attribution graphs exclude co-tenant peer links.
- **B**: Deploy active brute-force origin-bypass probes to unmask the third-party client's backend cleanly.
- **C**: Report all 500 unrelated co-tenants sharing `203.0.113.50` as hidden company subsidiaries.
- **D**: Delete DNS `A` records pointing to the CDN.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Accurate external models classify shared cloud/CDN layers transparently without inflating false corporate linkages or violating boundary ethics.

    - **Why B is incorrect**: Probing or bypassing third-party protective controls violates scope and OSINT ethical rules (`08-15`).
    - **Why C is incorrect**: Shared CDN IP co-tenancy is high-base-rate noise.
    - **Why D is incorrect**: Removing live production CDN records breaks site availability.

## 49. `M08-Q049` (GOSI-OBJ-02 | intermediate)

During an authorized organizational inventory check, an analyst discovers an unclaimed external cloud storage reference (`org-assets.storage-vendor.test`). What is the ONLY authorized handling action?

- **A**: Record the URL and CNAME pointer read-only and escalate defensively to the owning organization for immediate remediation—never access private files or claim unowned storage namespaces.
- **B**: Create the bucket in your personal account to test whether files arrive.
- **C**: Download all accessible records onto public GitHub as proof.
- **D**: Run automated dictionary brute-force uploads.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Responsible defensive assessment reports exposure metadata cleanly to asset owners without unauthorized data ingestion or resource squatting.

    - **Why B is incorrect**: Registering an organization's unclaimed bucket/CNAME hijacks operational traffic outside defensive remediation scope.
    - **Why C is incorrect**: Exfiltrating or publishing discovered data escalates a configuration defect into a data breach.
    - **Why D is incorrect**: Active payload uploads constitute unauthorized modification.

## 50. `M08-Q050` (GOSI-OBJ-05 | intermediate)

Running `osint-asn inventory-audit` (`LAB-08-08`) highlights four items: (A) a 2022 CT subdomain returning `NXDOMAIN`, (B) `staging-api.org.example` exposing port `5432` with 7 days on TLS cert, (C) `status.org.example` dangling CNAME, and (D) shared CDN `Server: cdn-edge`. Which TWO items warrant highest defensive priority?

- **A**: Item B (`5432` exposed database port + imminent TLS expiry) and Item C (`status.org.example` dangling external CNAME)
- **B**: Item A (`NXDOMAIN` 2022 artifact) and Item D (CDN header)
- **C**: Item D only
- **D**: All four equally as immediate emergencies

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Active exposed PostgreSQL (`5432`), 7-day certificate expiration risk, and unclaimed dangling CNAMEs pose immediate live organizational risk, unlike resolved CDN headers or dead historical logs.

    - **Why B is incorrect**: A dead historical subdomain (`NXDOMAIN`) requires no live patch, and normal CDN headers represent intended architecture.
    - **Why C is incorrect**: CDN edge headers indicate operational proxy usage rather than misconfiguration.
    - **Why D is incorrect**: Effective triage separates urgent live exposure from historical noise.

## 51. `M08-Q051` (GOSI-OBJ-01 | intermediate)

Why should technical infrastructure IOCs (IP addresses, short-lived campaign hostnames) always carry explicit observation timestamps (`first_seen`/`last_seen`) and expiration windows?

- **A**: Elastic cloud IPs reassign across unrelated owners rapidly and compromised sites get remediated, meaning stale undated indicators generate continuous false positives.
- **B**: JSON schemas prohibit unquoted integers without dates.
- **C**: DNS `SOA` serials reset every midnight UTC.
- **D**: Timestamps bypass RPKI ROA enforcement.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Indicator half-life limits how long an IP or endpoint remains reliably attributable to past activity (`08-17`).

    - **Why B is incorrect**: Temporal aging is an analytical necessity, not a JSON syntax requirement.
    - **Why C is incorrect**: `SOA` serials increment only upon zone changes.
    - **Why D is incorrect**: RPKI validates active routing declarations continuously regardless of historical IOC logs.

## 52. `M08-Q052` (GOSI-OBJ-01 | advanced)

Three commercial threat-intelligence aggregators independently list `198.51.100.77` as malicious, yet inspection shows Feeds B and C mirror Community List A without new primary telemetry, and List A scraped a shared proxy node from a 2024 sandbox trace. What analytical flaw occurred?

- **A**: Circular threat intelligence reporting—one stale unverified artifact echoed three times creates an illusion of independent multi-source corroboration.
- **B**: BGP valley-free routing inversion.
- **C**: DNSSEC key rollover mismatch.
- **D**: IPv6 compression truncation.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Re-syndicated aggregator feeds frequently amplify single false positives into fake consensus unless traced cleanly to primary evidence (`03-12`, `08-17`).

    - **Why B is incorrect**: Circular TI feeds involve publication dependency, not BGP transit policy.
    - **Why C is incorrect**: DNSSEC rollovers govern DNS zone signing.
    - **Why D is incorrect**: IPv4 addresses are 32-bit dotted quads without IPv6 `::` compression.

## 53. `M08-Q053` (GOSI-OBJ-05 | advanced)

In `Analysis of Competing Hypotheses` (`ACH`, `08-17`), domains `alpha.test` and `beta.test` both use `Let's Encrypt` DV certificates and rent VMs on the same huge regional cloud ASN (`AS64550`). Why is this evidence **non-diagnostic** between `H1: Common Operator` vs `H2: Unrelated Tenants`?

- **A**: Both hypotheses are completely consistent with massive-base-rate free ACME certs and popular cloud ASNs; only rare concurrent overlaps distinguish `H1` cleanly from `H2`.
- **B**: Only EV certificates work on cloud ASNs.
- **C**: Let's Encrypt violates DNS `CAA` rules on ASNs.
- **D**: ACH requires deleting all ASN evidence first.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Evidence occurring at high base rates across innocent infrastructure (`Let's Encrypt` + public cloud ASN) has zero diagnostic power to confirm shared control.

    - **Why B is incorrect**: DV certificates power millions of unrelated cloud workloads globally.
    - **Why C is incorrect**: Let's Encrypt enforces `CAA` checks rigorously.
    - **Why D is incorrect**: ACH evaluates every datum explicitly across hypotheses—revealing *which* facts discriminate versus which don't.

## 54. `M08-Q054` (GOSI-OBJ-05 | intermediate)

When running `osint-infra-graph` (`LAB-08-08`), why does excluding `cert:9988F` and `203.0.113.50` place `cafe-bakery.test` into its own singleton cluster while `org.example` and `staging-api.org.example` stay linked?

- **A**: `org.example` and `staging-api.org.example` remain connected via private non-supernode invariants (`198.51.100.0/26` `AS64520`, dedicated `cert:1001A`, custom `ns1.org.example`), whereas `cafe-bakery.test` touched only shared CDN supernodes.
- **B**: GraphML omits `.test` TLDs automatically.
- **C**: `osint-infra-graph` deletes every node matching `ASN` prefixes.
- **D**: `staging-api.org.example` shares no records with `org.example`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Filtering high-degree/shared CDN supernodes eliminates false cross-tenant collapses while preserving true dedicated organizational infrastructure links.

    - **Why B is incorrect**: TLD names (`*.test`) stay intact as full domain nodes.
    - **Why C is incorrect**: Dedicated organizational ASNs (`AS64520`) remain valid connecting nodes unless marked shared/threshold-exceeded.
    - **Why D is incorrect**: They share custom cert `1001A`, `ns1.org.example`, and `AS64520`.

## 55. `M08-Q055` (GOSI-OBJ-05 | intermediate)

What operational clue does an `SOA` record string `ns1.org.example hostmaster.org.example 2026121001 ...` provide during infrastructure reconnaissance?

- **A**: Primary authoritative master hostname (`mname`), administrative contact email label (`hostmaster@org.example`), and revision serial (`2026-12-10` rev `01`).
- **B**: List of all organizational employees and plaintext passwords.
- **C**: Exact physical server street latitude and longitude.
- **D**: Approved TLS intermediate CA public key.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    SOA exposes administrative zone origin metadata, dot-encoded contact alias (`rname`), change serial cadence, and refresh/minimum negative-cache timers.

    - **Why B is incorrect**: SOA contains no user accounts or credentials.
    - **Why C is incorrect**: DNS SOA records hold zero geographic coordinates.
    - **Why D is incorrect**: CA trust belongs to X.509 / DNS `CAA` (`08-05`), not `SOA`.

## 56. `M08-Q056` (GOSI-OBJ-05 | intermediate)

Which DNS record type most reliably discloses external email and SaaS integrations (such as Salesforce, Google Workspace, or domain-ownership verification tokens) without sending a single packet to webservers?

- **A**: `TXT` records (plus `MX` and `CNAME` targets)
- **B**: `PTR` records exclusively
- **C**: `SOA` retry timer
- **D**: `HINFO` CPU architecture string

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    SaaS onboarding (`TXT ...-verification=...`), `SPF` (`include:third-party.example`), `MX` targets, and third-party `CNAME`s map vendor ecosystems transparently.

    - **Why B is incorrect**: `PTR` resolves IP ownership back to hosting ISPs, rarely listing upstream SaaS apps.
    - **Why C is incorrect**: `SOA` retry timers govern zone transfers only.
    - **Why D is incorrect**: `HINFO` is largely obsolete (`RFC 8482` replaces verbose responses).

## 57. `M08-Q057` (GOSI-OBJ-05 | beginner)

In `tcpdump`, why must an OSINT analyst pass `-nn` (especially `-n`) when inspecting a saved offline `.pcap` file containing suspect external IPs?

- **A**: Without `-n`, `tcpdump` silently issues live reverse-DNS (`PTR`) lookups for every captured IP through your network resolver, leaking targets passively.
- **B**: `-nn` enables full HTTPS decryption without keys.
- **C**: `-nn` repairs damaged `.pcap` Ethernet checksums.
- **D**: `tcpdump` exits with an error unless `-nn` is supplied.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Default host-name lookup behavior during packet parsing causes unmasked live DNS traffic (`02-06`, `tcpdump` guide).

    - **Why B is incorrect**: `tcpdump -nn` simply disables IP/port name resolution cleanly.
    - **Why C is incorrect**: Offline read `-r` parses packets verbatim without rewriting checksums.
    - **Why D is incorrect**: `-nn` is optional syntactically, making forgetting it an easy OPSEC leak.

## 58. `M08-Q058` (GOSI-OBJ-05 | intermediate)

During a `Shodan` or `Censys` lookup of an authorized IPv4 prefix (`net:198.51.100.0/24`), why might a `3389/TCP` banner retrieved from Shodan already be closed or belonging to a different VM today?

- **A**: Exposure search engines cache asynchronous scan snapshots (`timestamp`); subsequent firewall updates or elastic VM recycling invalidate cached states until verified live within authorized scope.
- **B**: Shodan invents random port numbers above 1024.
- **C**: TCP port 3389 ignores firewalls cleanly.
- **D**: RDAP events automatically flush Shodan banners daily.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Always pair passive banner timestamps with authorized live validation before filing emergency tickets on dynamic cloud networks (`08-16`).

    - **Why B is incorrect**: Indexed banners come from real past responses observed at crawl time.
    - **Why C is incorrect**: Host firewalls filter 3389 cleanly once rules apply.
    - **Why D is incorrect**: RDAP and Shodan crawl cadences operate completely independently.

## 59. `M08-Q059` (GOSI-OBJ-01 | intermediate)

In the 7-stage professional infrastructure investigation workflow (`08-18`), why do analysts execute `RDAP` + `CT logs` + `Passive DNS` + `RouteViews` *before* sending direct `dig` or `curl -I` queries even on authorized domains?

- **A**: Passive discovery establishes complete historical context, avoids tipping off unnotified third-party lookalikes, and narrows active validation strictly to prioritized live assets.
- **B**: RDAP requires an active `curl` scan first to populate JSON.
- **C**: CT logs disappear once `dig` queries run.
- **D**: Passive tools decode local `.eml` attachments automatically.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Zero-touch passive baseline collection maximizes historical breadth and operational stealth while bounding active queries cleanly (`SOP 08-01`).

    - **Why B is incorrect**: RDAP reflects TLD/registrar records independently of target webservers.
    - **Why C is incorrect**: CT Merkle trees are permanent append-only public logs.
    - **Why D is incorrect**: CT/RDAP query external registries rather than local MIME blobs.

## 60. `M08-Q060` (GOSI-OBJ-01 | advanced)

Combining `osint-infra-time` across `historical_dns.json` and `rdap_records.json` (`LAB-08-03`) shows `portal.org.example` moved from `198.51.100.10` to `203.0.113.50` at `2025-12-01T00:00Z`, followed 15 minutes later by an RDAP `last changed` event (`2025-12-01T00:15Z`), with zero expiration/drop gap. How should the analyst interpret this correlation?

- **A**: Moderate-to-high confidence of a deliberate planned infrastructure migration (e.g., CDN onboarding / DNS reconfiguration) by the continuing domain holder rather than an ownership takeover.
- **B**: Conclusive evidence that a hijack occurred in BGP `AS64599`.
- **C**: Proof that `café-bakery.test` owns `org.example`.
- **D**: Evidence that DNSSEC failed.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Synchronized DNS transition + registrar metadata update without expiration drop or `serverHold` characterizes continuous authorized operational migration (`08-06`, `08-18`).

    - **Why B is incorrect**: CDN IP migrations occur via normal DNS updates without unauthorized BGP origin hijacks.
    - **Why C is incorrect**: Co-hosting behind `203.0.113.50` reflects CDN tenancy only.
    - **Why D is incorrect**: Scheduled migrations preserve DNSSEC signing cleanly.

