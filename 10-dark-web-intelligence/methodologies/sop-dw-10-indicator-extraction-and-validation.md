# SOP-DW-10: Indicator Extraction and Validation

- **Purpose**: Extract IPs, domains, hashes, and CVEs safely, apply `Defanging`, filter benign CDN/DNS warninglists, and enforce expiration dates.
- **Scope & Authorization**: Authorized internal security/OSINT scope only (`ETHICS.md`).
- **Prerequisites**: Normalized text or advisory JSON.
- **Recommended Tools**: `osint-dw-ioc`

## Decision Workflow

```mermaid
flowchart LR
    A["Start: SOP-DW-10"] --> B["Regex Extract -> Check Warninglist (RFC5737/CDN/8.8.8.8) -> Defang (`[.]`) -> Tag Expiry & Confidence"] --> C["Quality & Manifest Audit"]
```

## Mandatory Quality Checks & Limitations

- Verify provenance timestamps (`UTC`), `SHA-256` manifest integrity, and separation of facts vs inference.
- **Stop Condition / Limitation**: Prevent SIEM outages caused by unvetted CDN edge IPs or documentation ranges.
