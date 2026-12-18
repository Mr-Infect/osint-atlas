# SOP-DW-08: Organizational Exposure Assessment

- **Purpose**: Triage alleged credential/breach exposure alerts for domain scope, historical recycling, session-cookie risk, and passwordless MFA response.
- **Scope & Authorization**: Authorized internal security/OSINT scope only (`ETHICS.md`).
- **Prerequisites**: Written authorization from target asset owner.
- **Recommended Tools**: `osint-dw-dedup, osint-dw-monitor`

## Decision Workflow

```mermaid
flowchart LR
    A["Start: SOP-DW-08"] --> B["Verify Target Domain Scope -> Check Historical Legacy Overlap -> Prioritize Session Token Revocation & MFA -> Report Safely"] --> C["Quality & Manifest Audit"]
```

## Mandatory Quality Checks & Limitations

- Verify provenance timestamps (`UTC`), `SHA-256` manifest integrity, and separation of facts vs inference.
- **Stop Condition / Limitation**: Never ingest plaintext credentials or test allegedly leaked passwords against production auth.
