# Lesson 08-11: Certificate Transparency and Correlation

**Lesson ID:** `08-11` | **Estimated Study Duration:** 95 minutes | **Prerequisites:** `08-10` | **GOSI Alignment:** `GOSI-OBJ-03`, `GOSI-OBJ-05`

## Learning Objectives
1. Explain Certificate Transparency (`RFC 6962` / `RFC 9162`), Merkle hash trees, and Signed Certificate Timestamps (`SCTs`).
2. Extract historical subdomains, issuance timelines, and internal naming patterns passively from CT logs without sending packets to targets.
3. Filter false-attribution noise caused by multi-tenant SAN certificates, precertificate duplicates, and wildcard masking.

---

## 1. Why Certificate Transparency Exists
Before 2013, if a compromised or negligent Certificate Authority silently issued a rogue certificate for a domain, neither the domain owner nor internet defenders had any public audit ledger to detect it. **Certificate Transparency (`CT`, `RFC 6962`, updated `RFC 9162`)** enforces public accountability: browsers require CAs to publish every publicly trusted TLS certificate into **append-only, cryptographically verifiable Merkle Tree logs**.

### Merkle Trees & Signed Certificate Timestamps (`SCTs`)
1. When a CA submits a certificate (or pre-signed **Precertificate** carrying a poison OID extension `1.3.6.1.4.1.11129.2.4.3`), the CT log returns an **`SCT` (`Signed Certificate Timestamp`)**—a cryptographic promise to merge the entry into the tree within its **Maximum Merge Delay (`MMD`, typically 24h)**.
2. Periodically, the CT log computes pairwise cryptographic hashes from every leaf upward into a single **Root Hash** signed as a **Signed Tree Head (`STH`)**. Changing or retroactively deleting any historical leaf invalidates every ancestor hash up to the STH!

## 2. Passive Infrastructure Intelligence via CT Logs
Querying public CT aggregators (`crt.sh`, `Censys`, `Facebook CT`) or local enterprise CT mirrors delivers tremendous value with **zero packets hitting target nameservers**:
- **Zero-Noise Subdomain Discovery**: Internal dev portals (`staging-v2.org.example`), VPN gateways (`vpn.org.example`), and deprecated campaign microsites expose their hostnames publicly the instant an engineer enables HTTPS!
- **Precertificate vs. Leaf Pairs**: Notice `crt.sh` routinely displays *two rows* sharing one serial number—first the `Precertificate`, then the final signed `Leaf Certificate`. Deduplicate by `(issuer, serial_number)` so counts aren't artificially doubled.
- **Issuance Cadence Profiling**: Consistent 60-day renewals confirm continuous automated infrastructure maintenance, whereas an unrenewed expired cert often marks a decommissioned asset.

## 3. Guarding Against the Multi-Tenant SAN False-Attribution Trap
**Critical Analytical Rule:** Suppose `portal.org.example` appears in a CT log entry alongside 45 other domains inside one certificate's `SAN` field (`cafe-bakery.test`, `city-museum.test`, `civic-portal.org.example`).
- *Novice Mistake:* Concluding that `civic-portal.org.example` owns or operates `cafe-bakery.test` because they share a TLS certificate!
- *Reality:* Shared CDNs, website builders, and reverse-proxy PaaS providers routinely auto-provision unified multi-customer SNI certificates bundling dozens of unrelated small clients! Always inspect **SAN cardinality**, CA issuer patterns, and whether independent evidence (`RDAP`, `MX`, `NS`, content) corroborates shared ownership.

## 4. Practical Local CT Correlation (`Local processing`)

```bash
# Local processing: analyze synthetic CT log fixtures with automatic shared-CDN warnings
.venv/bin/osint-ct 08-network-and-infrastructure-osint/datasets/synthetic_infra/ct_logs.json --san-warn-threshold 5
```

**Expected Output Summary:** Produces deduplicated `issuer`, `serial`, UTC `not_before`/`not_after`, unique discovered hostnames (`staging.org.example`, `metrics.org.example`), plus an explicit `multi_tenant_warning` listing any certificate exceeding `5` distinct apex domains so downstream graph builders withhold false ownership edges!

## 5. Limitations & Common Mistakes
- **Wildcards Hide Leaf Subdomains**: A `*.org.example` wildcard certificate fulfills TLS for `secret.org.example` and `admin.org.example` without revealing either hostname inside CT logs!
- **Expired Assets Remain in Logs Forever**: Because CT logs are immutable append-only ledgers, a hostname printed in a 2021 CT record may no longer resolve in DNS today (`NXDOMAIN`). Always verify active status separately before recommending remediation.

## 6. Key Takeaways & References
- CT provides stealthy passive hostname discovery and timeline integrity via Merkle trees, yet shared SAN certificates across unrelated apex domains carry near-zero attribution weight alone.
- IETF `RFC 9162` (`Certificate Transparency v2.0`, [https://datatracker.ietf.org/doc/html/rfc9162](https://datatracker.ietf.org/doc/html/rfc9162)) & Sectigo `crt.sh` ([https://crt.sh/](https://crt.sh/))
- **Next Lesson:** [08-12: Domain and Subdomain Relationship Analysis](08-12-domain-and-subdomain-relationship-analysis.md)
