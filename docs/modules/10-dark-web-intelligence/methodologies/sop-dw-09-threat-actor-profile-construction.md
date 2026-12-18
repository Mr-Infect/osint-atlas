# SOP-DW-09: Threat Actor Profile Construction

- **Purpose**: Synthesize verified intrusion sets, campaigns, MITRE ATT&CK patterns, and infrastructure overlaps via `ACH` counterfactuals.
- **Scope & Authorization**: Authorized internal security/OSINT scope only (`ETHICS.md`).
- **Prerequisites**: Vetted indicators and behavioral histories.
- **Recommended Tools**: `osint-dw-actors`

## Decision Workflow

```mermaid
flowchart LR
    A["Start: SOP-DW-09"] --> B["Separate Tool vs Campaign vs Actor -> Run ACH (Shared SaaS/Builder vs Common Control) -> Score ICD-203 Confidence"] --> C["Quality & Manifest Audit"]
```

## Mandatory Quality Checks & Limitations

- Verify provenance timestamps (`UTC`), `SHA-256` manifest integrity, and separation of facts vs inference.
- **Stop Condition / Limitation**: Never equate shared languages, UTC hours, or commodity malware with confirmed individual identity.
