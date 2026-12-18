# Lesson 08-05: DNS Record Types and DNSSEC

**Lesson ID:** `08-05` | **Estimated Study Duration:** 110 minutes | **Prerequisites:** `08-04` | **GOSI Alignment:** `GOSI-OBJ-03`, `GOSI-OBJ-05`

## Learning Objectives
1. Interpret all 13 core DNS resource record types (`A`, `AAAA`, `CNAME`, `MX`, `NS`, `TXT`, `SOA`, `PTR`, `SRV`, `CAA`, `DS`, `DNSKEY`, `RRSIG`) in authorized infrastructure assessments.
2. Explain the DNSSEC cryptographic trust chain linking parent `DS` records to child `DNSKEY` (KSK/ZSK) and `RRSIG` signatures.
3. Identify common operational caveats including wildcard masking, apex `CNAME` restrictions, and DNSSEC privacy limitations.

---

## 1. Core DNS Resource Records for OSINT Investigations

| RR Type | RFC | Data Format / Semantics | Analytical Value in OSINT |
|---|---|---|---|
| `A` | `1035` | 32-bit IPv4 address (`198.51.100.10`) | Identifies active hosting endpoint, CDN PoP, or load balancer |
| `AAAA` | `3596` | 128-bit IPv6 address (`2001:db8::10`) | Dual-stack presence; sometimes overlooks firewall parity with IPv4 |
| `CNAME` | `1035` | Canonical target alias (`app.org.example -> edge.saas.test`) | Reveals SaaS providers, CDNs, or dangling takeover risks if SaaS tenant lapses |
| `MX` | `1035` | Preference integer + mail gateway (`10 mx1.mail.example`) | Discloses email provider (`M365`, `Google`, self-hosted) without touching mail ports |
| `NS` | `1035` | Authoritative nameserver hostname | Reveals DNS provider (`Cloudflare`, `Route53`, registrar parking); shared NS is non-exclusive! |
| `TXT` | `1464` | Arbitrary text strings (`v=spf1 ...`, `verify=...`) | Goldmine for `SPF` authorized IP blocks, `DMARC`, and third-party SaaS onboarding tokens |
| `SOA` | `1035` | Primary `mname`, hostmaster `rname`, `serial`, timers | `serial` (`YYYYMMDDnn`) reveals change frequency; `mname` occasionally exposes internal primary NS |
| `PTR` | `1035` | Reverse pointer under `in-addr.arpa` / `ip6.arpa` | Maps IP back to ISP or cloud host naming hints (`pool-198-51-100.isp.test`) |
| `SRV` | `2782` | `_service._proto.name -> priority weight port target` | Exposes SIP, XMPP, LDAP, or Federation ports (`_sip._tls.org.example`) |
| `CAA` | `8659` | `flags tag value` (`0 issue "letsencrypt.org"`) | Lists Certificate Authorities authorized to issue TLS certs for the domain |

*Architectural Rule (`RFC 1034`):* An apex zone (`org.example.`) **cannot hold a standard `CNAME`** alongside `SOA` and `NS` records (DNS providers emulate apex aliasing internally via synthetic `ALIAS`/`ANAME` flattening to return direct `A`/`AAAA` answers).

## 2. DNSSEC Cryptographic Record Types (`DS`, `DNSKEY`, `RRSIG`)
Standard DNS runs unauthenticated over UDP, exposing resolvers to on-path spoofing or cache poisoning. **DNSSEC (`RFC 4033–4035`)** protects *data origin authenticity* and *integrity* using public-key signatures over each RRset (`A`, `MX`, `TXT`):
- **`DNSKEY` (`RFC 4034`)**: Publishes the zone's **Zone Signing Key (`ZSK`, flags 256)** that signs daily RRsets and the **Key Signing Key (`KSK`, flags 257)** that signs the `DNSKEY` set itself.
- **`DS` (`Delegation Signer`)**: Placed inside the **parent TLD zone** (`.org` or `.example`), holding a cryptographic hash (`SHA-256`) of the child zone's `KSK` so resolvers verify delegation without manual trust keys per domain.
- **`RRSIG`**: Digital signature + `inception`/`expiration` timestamps covering an entire RRset of the same name, class, and type. Resolvers check signatures down from the Root trust anchor and set the **`AD` (`Authentic Data`)** flag when valid.

> **Critical Limitation:** DNSSEC provides **integrity and authenticity, NOT encryption**. Queries and signed answers remain visible in plaintext unless wrapped inside `DoT`/`DoH`. Furthermore, `NSEC`/`NSEC3` denial-of-existence proofs originally enabled *zone walking* unless mitigated by opt-out or minimally covering `NSEC` synthesis.

## 3. Reverse DNS (`PTR`) & `SOA` Inspection Commands

```bash
# External network request (benign documentation domain example.org, read-only):
dig example.org SOA TXT CAA MX +dnssec

# Local processing: parse synthetic DNS records including RRSIG & CAA safely offline
.venv/bin/osint-dns 08-network-and-infrastructure-osint/datasets/synthetic_infra/dns_records.json
```

**Expected Output Interpretation:** Look closely at two numbers inside `SOA`: the `serial` (`2026121501` -> Dec 15, 2026 rev 01) and the `minimum` negative-cache TTL (`300`). In `PTR` checks, forward-confirmed reverse DNS (`FCrDNS`: `IP -> PTR host -> A IP` matching symmetrically) separates authentic ISP/mail gateways from trivially editable `PTR` spoofs.

## 4. Common Mistakes, Limitations & Safety
- **Wildcard DNS (`*.org.example`)**: Resolvers return the wildcard `A` IP for any nonexistent subdomain (`randomxyz.org.example`), causing naive subdomain scripts to report thousands of fake assets unless baseline wildcard probes are filtered first.
- **Unauthorized Zone Transfers (`AXFR`)**: Attempting `dig AXFR @ns.target.test` against third-party nameservers without written authorization probes misconfigurations outside passive OSINT scope; restrict `AXFR` tests strictly to owned/authorized labs.

## 5. Key Takeaways & References
- Inspect `TXT`, `MX`, `CAA`, `SOA`, and `SRV` alongside `A`/`AAAA`—they reveal external mail providers, allowed Certificate Authorities, and SaaS dependencies cleanly.
- IETF `RFC 4033–4035` ([https://datatracker.ietf.org/doc/html/rfc4033](https://datatracker.ietf.org/doc/html/rfc4033)) & `RFC 8659` (`CAA`, [https://datatracker.ietf.org/doc/html/rfc8659](https://datatracker.ietf.org/doc/html/rfc8659))
- **Next Lesson:** [08-06: Passive DNS and Historical Infrastructure](08-06-passive-dns-and-historical-infrastructure.md)
