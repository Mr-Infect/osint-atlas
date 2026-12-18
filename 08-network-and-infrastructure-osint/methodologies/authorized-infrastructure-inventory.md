# SOP 08-01 — Authorized Organizational Infrastructure Inventory

**Purpose:** Establish a reproducible, legally bounded external asset baseline for owned or explicitly authorized domains, prefixes, ASNs, cloud buckets, and web applications without disruptive active scanning.

```mermaid
flowchart TD
    A["Written Scope Authorization"] --> B["Collect Authoritative Seeds (Apex Domains, Org ASNs)"]
    B --> C["Passive Discovery: CT Logs, RDAP, Passive DNS, Registry Filings"]
    C --> D["Validate Live Resolution (Direct Authorized dig/dnsx Only Within Scope)"]
    D --> E["Classify Hosting: Dedicated IP vs Shared CDN vs SaaS CNAME"]
    E --> F["Verify SHA-256 Evidence Manifest + Delta Diff Report"]
```

## Decision Rules

1. **Scope Gate First**: Verify apex domain spelling, wildcard boundaries (`*.org.example` vs third-party SaaS endpoints), and approved probe rates before transmitting packets.
2. **Passive Before Direct**: Harvest `crt.sh`/CT fixtures, RDAP JSON, and passive DNS logs before resolving hostnames directly via `dig` or `dnsx`.
3. **CDN/SaaS Segregation**: Tag cloud-fronted `CNAME` endpoints (`cdn.cloud-vendor.test`) separately from dedicated origin prefixes (`203.0.113.0/24`) so vulnerability teams never flag third-party infrastructure as owned hardware.
4. **Dangling DNS Screening**: Flag `CNAME` entries pointing to unclaimed SaaS tenant endpoints as high-priority defensive remediation items rather than exploiting them.
