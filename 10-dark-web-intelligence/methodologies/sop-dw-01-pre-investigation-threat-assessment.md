# SOP-DW-01: Pre-Investigation Threat Assessment

- **Purpose**: Define legal authorization, asset exposure, browser/JS threats, psychological harm risks, and explicit Stop Conditions before touching any research workstation.
- **Scope & Authorization**: Authorized internal security/OSINT scope only (`ETHICS.md`).
- **Prerequisites**: Legal counsel sign-off + defined PIR + zero unauthorized scope.
- **Recommended Tools**: `osint-opsec`

## Decision Workflow

```mermaid
flowchart LR
    A["Start: SOP-DW-01"] --> B["Check Written Auth -> Classify Source Tier -> Pick Isolation Profile -> Sign Risk Checklist"] --> C["Quality & Manifest Audit"]
```

## Mandatory Quality Checks & Limitations

- Verify provenance timestamps (`UTC`), `SHA-256` manifest integrity, and separation of facts vs inference.
- **Stop Condition / Limitation**: Halt immediately if scope overlaps unowned private targets or unlawful media.
