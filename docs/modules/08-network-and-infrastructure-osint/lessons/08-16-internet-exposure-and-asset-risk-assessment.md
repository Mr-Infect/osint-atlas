# Lesson 08-16: Internet Exposure and Asset Risk Assessment

**Lesson ID:** `08-16` | **Estimated Study Duration:** 90 minutes | **Prerequisites:** `08-01`, `08-12`, `08-15` | **GOSI Alignment:** `GOSI-OBJ-02`, `GOSI-OBJ-05`

## Learning Objectives
1. Design an authorized External Attack Surface Management (EASM) inventory workflow combining passive telemetry (`Shodan`/`Censys`/`CT`/`RDAP`) with rate-limited authorized checks.
2. Triage common defensive exposure findings (`forgotten staging hosts`, `expiring certificates`, `permissive SPF/DMARC`, `dangling CNAMEs`, `exposed admin ports`) without running intrusive exploits.
3. Explain why cached exposure engine entries suffer staleness and how to handle third-party findings responsibly.

---

## 1. Authorized External Exposure Assessment vs. Invasive Scanning
Organizations routinely forget what hosts they left facing the internet: legacy test servers, unrenewed certificates, decommissioned contractor `CNAME` aliases, or permissive `~all`/`none` DMARC records. **External Asset Risk Assessment** identifies those blind spots *defensively* for an owning organization under documented authorization.

| Assessment Input | Collection Class | Verification Rule |
|---|---|---|
| Public CT logs (`crt.sh`) & `RDAP` | Passive Collection | Surface shadow subdomains & nearing expirations safely |
| `Shodan` / `Censys` / `URLScan` cached banners | Passive Telemetry | Always re-verify staleness timestamp (`crawled_at`) before filing tickets |
| Authorized DNS resolution (`dig` / `dnsx`) | Direct Authorized Scope | Test wildcard baseline first; verify `CNAME` targets resolve cleanly |
| HTTP/TLS metadata (`curl -I`, `openssl`) | Direct Authorized Scope | Inspect headers, HSTS, TLS expiry, missing redirect-to-HTTPS |

> **Ethical & Coordinated Disclosure Rule:** Never authenticate into exposed consoles, probe default credentials, exfiltrate data from open storage, or scan unowned networks. When authorized scope encounters exposed operational services, capture banner metadata only (`SSH-2.0-...`, HTTP status `200`, TLS expiry) and report remediation urgently to the asset owner.

## 2. Defensive Exposure Triage Rubric

```mermaid
flowchart TD
    F["Candidate Asset Finding"] --> S{"Owned & In-Scope?"}
    S -- No --> EXCL["Exclude / Log Third-Party Vendor Boundary"]
    S -- Yes --> C{"Active Today or Historical Cache?"}
    C -- Stale Cache --> ARCH["Archive Historical Context Only"]
    C -- Active --> P["Prioritize: Expired Certs, Dangling CNAME, Unprotected Admin Ports, DMARC p=none"]
```

- **Priority 1 (Immediate)**: Exposed administrative ports (`3389`, management databases) on dedicated owned prefixes, dangling `CNAME` pointing to unclaimed external tenants, or wildcard `DMARC p=none` / absent `SPF` enabling brand spoofing.
- **Priority 2 (Planned Hardening)**: TLS certificates expiring within 14 days, missing `HSTS`/`CSP`, or unencrypted HTTP endpoints on staging portals.
- **De-Prioritized**: Deprecated hostnames appearing in 2022 CT logs returning `NXDOMAIN` today.

## 3. Practical Defensive Inventory Check (`Local processing`)

```bash
# Local processing: evaluate an authorized organizational inventory for expiring certs, weak email auth & dangling CNAMEs
.venv/bin/osint-asn inventory-audit 08-network-and-infrastructure-osint/datasets/synthetic_infra/cloud_inventory.json
```

**Interpretation Guidelines:** Notice how distinguishing *owned dedicated prefixes* (`198.51.100.0/24`) from *managed SaaS CNAMEs* prevents remediation teams from wasting hours hunting nonexistent local servers!

## 4. Key Takeaways & References
- Cached exposure portals speed triage, yet staleness and multi-tenancy require explicit scope confirmation and active-vs-historical separation before reporting vulnerabilities.
- FIRST Coordinated Vulnerability Disclosure Guidelines & NIST `SP 800-115` Overview: [https://csrc.nist.gov/publications/detail/sp/800-115/final](https://csrc.nist.gov/publications/detail/sp/800-115/final)
- **Next Lesson:** [08-17: Threat Intelligence Enrichment and Attribution](08-17-threat-intelligence-enrichment-and-attribution.md)
