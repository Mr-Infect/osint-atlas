# Lesson 08-06: Passive DNS and Historical Infrastructure

**Lesson ID:** `08-06` | **Estimated Study Duration:** 90 minutes | **Prerequisites:** `08-04`, `08-05` | **GOSI Alignment:** `GOSI-OBJ-01`, `GOSI-OBJ-05`

## Learning Objectives
1. Explain how Passive DNS (pDNS) collectors capture resolver-to-authoritative answers without querying targets or inspecting individual user PII.
2. Reconstruct infrastructure timelines (`first_seen`, `last_seen`, `rrtype` pivots) across hosting migrations and nameserver swaps.
3. Diagnose pDNS blind spots including sensor bias, low-TTL churn, CDN rotation, and shared-hosting false positives.

---

## 1. Architecture of Passive DNS (`pDNS`)
When millions of users resolve `portal.org.example`, recursive resolvers periodically encounter cache misses and send iterative queries out to authoritative nameservers. Pioneered by Florian Weimer (2004), **Passive DNS** deploys passive network sensors **above** recursive resolvers—capturing only anonymized cache-miss *authoritative responses* (`qname`, `rrtype`, `rdata`, `first_seen`, `last_seen`, `count`).

```
[Client] --(Private Stub Query, NOT Logged)--> [Recursive Resolver] --(Cache-Miss Response Captured)--> [pDNS Database]
```

Because sensors sit *after* the recursive aggregator rather than on client access links, user IP addresses never enter properly engineered pDNS stores (`Farsight DNSDB`, `CIRCL Passive DNS`, `VirusTotal` passive DNS). And because the archive stores historical snapshots, investigators inspect years of DNS transitions without sending a single packet to the target infrastructure!

## 2. Analytical Value: Timelines, Hosting Shifts & Parked Periods
Reading current `A` records tells you only where a host lives **today**. Passive DNS uncovers critical historical behaviors:
- **Pre-CDN Origin Exposure (Historical Note)**: Historically, an organization might host `shop.org.example` on `203.0.113.55` directly for two years before migrating behind a CDN edge proxy (`198.51.100.10`). *Ethical boundary:* Historical public records document timeline context for organizational audits or attribution, NEVER authorization to target/bypass live third-party CDN protections.
- **Fast-Flux & Rotating Pools**: Rapid `first_seen`/`last_seen` turnover across dozens of unrelated consumer/residential ASNs at 60-second TTLs suggests resilient load-balancing or suspicious botnet/fast-flux rotation, requiring ASN/BGP verification.
- **Registrar Parking Transitions**: Spotting a domain pointing cleanly to `parked.registrar.test` between active business periods confirms an intervening ownership lapse or re-registration rather than uninterrupted operator continuity!

## 3. Worked Timeline Reconstruction (`Local processing`)

```bash
# Local processing: reconstruct UTC infrastructure transitions across DNS, RDAP & CT fixtures
.venv/bin/osint-infra-time \
  --dns 08-network-and-infrastructure-osint/datasets/synthetic_infra/historical_dns.json \
  --rdap 08-network-and-infrastructure-osint/datasets/synthetic_infra/rdap_records.json
```

**Interpretation Guidelines:** Compare DNS IP change timestamps directly against `RDAP` `"last changed"` and `"registration"` events:
- IP switch *before* a registrar transfer or domain expiration drop indicates normal hosting migration under the original owner.
- Nameserver swap to unrelated privacy/cloud DNS immediately *after* an expiration drop/re-registration strongly supports an **ownership handoff** (severing pre-transfer attribution!).

## 4. Limitations, Bias & Common Mistakes
- **Sensor Geographic Bias**: A regional European or enterprise pDNS sensor sees almost zero traffic for niche local domains queried exclusively by users on another continent; *absence from pDNS never proves non-existence*.
- **Subdomain Explosion / Wildcards**: Scanners probing random nonexistent prefixes against a wildcard zone (`*.org.example`) pollute pDNS tables with thousands of garbage `qname` entries unless filtered.
- **Stale IP Reuse**: Seeing `bad.test` resolve to `192.0.2.88` in 2022 and `innocent.example` resolve to `192.0.2.88` in 2026 reflects routine VPS IP recycling—never merge non-concurrent timelines!

## 5. Key Takeaways & References
- Passive DNS reconstructs domain-IP history completely offline relative to targets, but requires strict timestamp overlap checks and awareness of sensor coverage gaps.
- FIRST Passive DNS Exchange Format (`draft-dulaunoy-dnsop-passive-dns-cof`) & `CIRCL Passive DNS`: [https://www.circl.lu/services/passive-dns/](https://www.circl.lu/services/passive-dns/)
- **Next Lesson:** [08-07: WHOIS, RDAP, and Domain Registration](08-07-whois-rdap-and-domain-registration.md)
