# Lesson 08-12: Domain and Subdomain Relationship Analysis

**Lesson ID:** `08-12` | **Estimated Study Duration:** 90 minutes | **Prerequisites:** `08-05`, `08-11` | **GOSI Alignment:** `GOSI-OBJ-03`, `GOSI-OBJ-05`

## Learning Objectives
1. Combine passive CT, passive DNS, and web archive sources (`03-08`) with scope-authorized resolution (`DNSx`, `Amass`, `Subfinder`) to map domain hierarchies safely.
2. Interpret `CNAME` vendor chains, subdomain delegation (`NS` inside child zones), and defensive dangling-DNS (`subdomain takeover` risk) hygiene.
3. Implement wildcard resolution filtering so bogus synthesized subdomains never corrupt organizational inventories.

---

## 1. Subdomain Architecture & Why Hierarchies Leak Context
Subdomain trees (`auth.vpn.eu.org.example`) map directly onto engineering org charts, SaaS procurement decisions, and regional deployments:
- **Geographic / Environment Splits**: `dev.`, `staging.`, `uat.`, `ap-south.` indicate asset lifecycle and operational sensitivity.
- **Delegated Child Zones**: When `docs.org.example` carries its own `NS` record pointing to an external vendor (`ns1.helpdesk-saas.test`), the parent team handed DNS authority for that subtree cleanly to a third party.
- **Third-Party `CNAME` Links**: `status.org.example CNAME org-example.statuspage.test` exposes every external cloud vendor embedded in the organization's perimeter—including **dangling CNAMEs** where the SaaS account closed (`NXDOMAIN` or provider `NoSuchBucket` / `Unclaimed Site` error) while `org.example`'s DNS record remained active!

## 2. Passive vs. Authorized Active Subdomain Workflows

```mermaid
flowchart LR
    P["Passive Sources: CT Logs + pDNS + Search Engines + Wayback CDX"] --> D["Deduplicate Candidate FQDNs"]
    D --> W{"Authorized Assessment Scope?"}
    W -- Yes --> B["Test Wildcard Baseline First (2 random UUID labels)"]
    B --> R["Resolve Valid Candidates via Rate-Limited dnsx / dig"]
    W -- No --> OUT["Deliver Passive Candidates + Explicitly Flag Unverified Live State"]
    R --> OUT
```

*Tool Selection Discipline:*
- **Passive Only (`Subfinder -passive`, `Amass enum -passive`)**: Safe passive aggregation when touching target DNS directly is prohibited; remember API rate keys govern completeness.
- **Authorized Verification (`DNSx`)**: Resolves candidate lists at explicit rate caps against trusted resolvers—only run against explicitly owned or authorized scope!

## 3. Detecting & Filtering DNS Wildcards
Imagine `org.example` configures `*.org.example A 198.51.100.77`. Before testing 5,000 candidate names, always query two cryptographically random impossible hostnames (`9f3c8a1b7e.org.example`, `4d2e9b0a1c.org.example`). If both resolve to `198.51.100.77` with matching `TTL`/`CNAME`, filter any candidate returning that identical baseline fingerprint—otherwise your inventory hallucinates 5,000 nonexistent applications!

## 4. Safe Local Filtering Example (`Local processing`)

```bash
# Local processing: inspect offline DNS fixture for CNAME targets and wildcard checks
.venv/bin/osint-dns 08-network-and-infrastructure-osint/datasets/synthetic_infra/dns_records.json --detect-cnames
```

**Interpretation Guidance:** Highlight `CNAME` chains terminating outside the organization's apex zone (`saas-vendor.test`) separately from owned IPs (`198.51.100.0/24`) so vulnerability managers prioritize orphaned records for *defensive removal*. Never claim an unclaimed SaaS bucket/tenant during an assessment—report the dangling DNS evidence for immediate internal cleanup.

## 5. Limitations & Common Mistakes
- **Brute-Force Noise**: Launching high-speed wordlist DNS brute-forcing against third-party domains without explicit permission floods authoritative servers, triggers abuse blocks, and adds zero analytical insight over curated CT/pDNS discovery.
- **Stale Historical Subdomains**: Resurrecting 2019 CT subdomains blindly without marking verification timestamps misleads incident responders during asset triage.

## 6. Key Takeaways & References
- Combine CT + passive DNS + archive URLs first; probe wildcard baselines before any authorized live validation; flag third-party `CNAME` pointers clearly to separate SaaS risk from core hardware.
- OWASP Amass ([https://github.com/owasp-amass/amass](https://github.com/owasp-amass/amass)) & ProjectDiscovery Subfinder ([https://github.com/projectdiscovery/subfinder](https://github.com/projectdiscovery/subfinder))
- **Next Lesson:** [08-13: HTTP Metadata and Web Technology Analysis](08-13-http-metadata-and-web-technology-analysis.md)
