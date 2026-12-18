# SOP 08-02 — DNS Intelligence Collection & Historical Correlation

**Purpose:** Collect current and historical DNS records cleanly while accounting for TTL caching, recursive resolver skew, DNSSEC validation, and passive DNS observation bias.

```mermaid
flowchart LR
    Q["Target Domain"] --> P["Passive DNS Archive"]
    Q --> R["Direct Trace (dig +trace +dnssec)"]
    P --> N["Normalize UTC Timestamps & RRsets"]
    R --> N
    N --> C{"Shared NS / Shared IP?"}
    C -- Yes --> W["Test Multi-Tenant Hosting vs Co-Ownership"]
    C -- No --> M["Correlate MX, TXT Verification Tokens, SOA"]
```

## Decision Rules

- **Query Isolation (`Direct network request`)**: Run live queries only inside authorized scope or isolated test resolvers; never leak sensitive target strings through untrusted corporate recursive resolvers during confidential investigations.
- **Inspect All Relevant RRsets**: Query `A`, `AAAA`, `NS`, `MX`, `TXT`, `SOA`, `CAA`, and `DS/DNSKEY`; `TXT` SPF includes and vendor verification hashes (`vendor-verify=...`) frequently expose external integrations without touching target servers.
- **Negative & Cache Hygiene**: Compare TTL countdowns across multiple resolvers and record query UTC time + resolver identity on every capture.
