# SOP 08-03 — RDAP & RIR Registry Correlation

**Purpose:** Extract structured domain registration and IP allocation metadata across ICANN registrars (`RDAP`) and the five Regional Internet Registries (`ARIN`, `RIPE NCC`, `APNIC`, `LACNIC`, `AFRINIC`) without misinterpreting GDPR-redacted or proxy fields.

```mermaid
flowchart TD
    I["Input: Domain or IP Block"] --> T{"Resource Type?"}
    T -- Domain --> RD["Query Authoritative TLD / Registrar RDAP"]
    T -- IP Prefix --> RIR["Identify Assigned RIR via IANA Bootstrap"]
    RD --> ST["Check EPP Status Flags & Dates"]
    RIR --> PO["Compare Allocation vs Sub-Assignment vs Route Object"]
    ST --> V["Assign Confidence Tier (Account for Privacy Shield / Redaction)"]
    PO --> V
```

## Decision Rules

1. **Prefer RDAP Over Legacy WHOIS**: RDAP delivers standardized JSON roles (`registrar`, `registrant`, `abuse`, `technical`), ISO-8601 `events` (`registration`, `last changed`, `expiration`), and uniform notice codes (`redacted for privacy`).
2. **EPP Status Triage**: Distinguish benign `clientTransferProhibited` locks from `clientHold`/`serverHold` (suspension by registrar or registry).
3. **Allocation != Operation**: An ISP holding an IPv4 `/16` RIR block routinely leases individual `/24` or `/28` subnets to thousands of independent subscribers; inspect specific sub-allocation (`inetnum`/`NetRange`) records before linking IP holders.
