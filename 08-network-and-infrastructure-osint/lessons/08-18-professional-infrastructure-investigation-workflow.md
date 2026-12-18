# Lesson 08-18: Professional Infrastructure Investigation Workflow

**Lesson ID:** `08-18` | **Estimated Study Duration:** 90 minutes | **Prerequisites:** `08-01` through `08-17` | **GOSI Alignment:** `GOSI-OBJ-01`, `GOSI-OBJ-02`, `GOSI-OBJ-03`, `GOSI-OBJ-05`

## Learning Objectives
1. Execute a disciplined, end-to-end 7-stage network and infrastructure investigation integrating DNS, RDAP, BGP, PKI/CT, `.eml`, and cloud/CDN evidence.
2. Package raw protocol outputs, UTC timelines, SHA-256 chain-of-custody manifests, and alternative hypotheses cleanly into executive and technical intelligence reports.
3. Self-audit analytical conclusions against confirmation bias, supernode errors, and scope creep before briefing stakeholders.

---

## 1. The 7-Stage End-to-End Infrastructure Pipeline

```mermaid
flowchart TD
    S1["1. Scope & Authorization Gate"] --> S2["2. Passive Collection (RDAP, CT, pDNS, RIS)"]
    S2 --> S3["3. Authorized Live Queries (Scoped DNS/TLS/HTTP)"]
    S3 --> S4["4. Offline Protocol Parsing (X.509, .eml, CIDR/BGP)"]
    S4 --> S5["5. Temporal Alignment & Supernode Filtering"]
    S5 --> S6["6. ACH Attribution & Confidence Calibration"]
    S6 --> S7["7. Evidence Hashing & Structured Report Delivery"]
```

### Checklist Across Stages
1. **Scope & OPSEC Gate**: Confirm reserved/authorized assets only, verify local VPN/Tor/sandbox compartmentalization if warranted (`02-08`), and avoid blasting unverified subdomains with blind active scanners.
2. **Passive First**: Pull CT history (`osint-ct`), RDAP registration/RIR records (`osint-rdap`), and BGP path/ROA fixtures (`osint-asn`) before touching target endpoints.
3. **Preserve Raw Protocol Captures**: Save exact JSON responses, `.eml` files, PEM certificates, and `dig` outputs verbatim, generating immutable hashes immediately (`osint-manifest`).
4. **Offline Deep Inspection**: Inspect `.eml` hops bottom-to-top (`osint-eml`), validate OpenSSL trust chains (`osint-x509`), and classify CIDR ownership (`osint-asn`).
5. **Synthesize Chronology (`osint-infra-time`)**: Align DNS switches against RDAP transfers and CT issuances on unified UTC timelines so stale non-overlapping artifacts fall away cleanly.
6. **Challenge Links via ACH (`osint-infra-graph`)**: Ask explicitly: *Could shared hosting, a CDN edge, a parking page, or an acquisition explain this link better than shared ongoing control?*
7. **Report With Honest Uncertainty**: Separate *Observed Technical Facts* (`"CT log entry SCT 2026-10-01 covered host-a.example and host-b.example"`) from *Analytical Judgments* (`"Moderate Confidence they share deployment control, pending registrar overlap"`).

## 2. Reproducible Verification Command Workflow (`Local processing`)

```bash
# Local processing: end-to-end verification sequence against local dataset fixtures
.venv/bin/osint-dns 08-network-and-infrastructure-osint/datasets/synthetic_infra/dns_records.json
.venv/bin/osint-ct 08-network-and-infrastructure-osint/datasets/synthetic_infra/ct_logs.json
.venv/bin/osint-infra-time \
  --dns 08-network-and-infrastructure-osint/datasets/synthetic_infra/historical_dns.json \
  --rdap 08-network-and-infrastructure-osint/datasets/synthetic_infra/rdap_records.json \
  --ct 08-network-and-infrastructure-osint/datasets/synthetic_infra/ct_logs.json
```

## 3. Pre-Release Quality Gate (Review Before Delivering Any Report)
- Every technical claim traces directly to a hashed primary artifact in the case manifest.
- Every shared IP, nameserver, or certificate node is explicitly evaluated for multi-tenant CDN/cloud masking.
- Non-target innocent co-tenants (unrelated domains sharing an edge IP) are explicitly omitted from threat-actor charts or redacted responsibly.
- All indicators carry `observed_utc` timestamps and clear expiration caveats.

## 4. Module Transition & References
You have completed the 18 core technical chapters of **Module 08**. Next, apply your operational judgment across the **27 Tool Guides**, **8 Hands-On Laboratories (`LAB-08-01`–`08-08`)**, **3 Case Studies**, and **60 Assessment Questions** before tackling the integrated **Phase 4 Capstone** (`16-capstone-investigations/capstone-phase-04-multimedia-infrastructure/`).
- Berkeley Protocol on Digital Open Source Investigations (UN OHCHR & UC Berkeley HRC) & GIAC GOSI Objectives (`SOURCES.md`).
