# SOP-DW-03: Source Selection and Collection Planning

- **Purpose**: Select strictly allowlisted official advisories (`CISA`, `FBI`), STIX/TAXII mirrors, or synthetic cyber-range feeds driven by explicit PIRs.
- **Scope & Authorization**: Authorized internal security/OSINT scope only (`ETHICS.md`).
- **Prerequisites**: Approved PIR + verified source allowlist.
- **Recommended Tools**: `osint-dw-collect`

## Decision Workflow

```mermaid
flowchart LR
    A["Start: SOP-DW-03"] --> B["Map PIR -> Filter to Allowlisted Feeds -> Set Rate Caps & Timeouts -> Record Acquisition Plan"] --> C["Quality & Manifest Audit"]
```

## Mandatory Quality Checks & Limitations

- Verify provenance timestamps (`UTC`), `SHA-256` manifest integrity, and separation of facts vs inference.
- **Stop Condition / Limitation**: Reject blanket `.onion` link spidering or joining gated criminal forums.
