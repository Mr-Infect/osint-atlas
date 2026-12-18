# SOP-DW-07: Ransomware Intelligence Assessment

- **Purpose**: Evaluate public ransomware claims, `CISA #StopRansomware` advisories, ATT&CK techniques, and rebranding uncertainty without touching victim dumps.
- **Scope & Authorization**: Authorized internal security/OSINT scope only (`ETHICS.md`).
- **Prerequisites**: Public advisory corpus + synthetic/approved claim summaries.
- **Recommended Tools**: `osint-dw-ioc, ATT&CK Navigator`

## Decision Workflow

```mermaid
flowchart LR
    A["Start: SOP-DW-07"] --> B["Confirm Victim Freshness -> Check Multi-Brand Duplication -> Extract ATT&CK TTPs -> Draft Defender Bulletin"] --> C["Quality & Manifest Audit"]
```

## Mandatory Quality Checks & Limitations

- Verify provenance timestamps (`UTC`), `SHA-256` manifest integrity, and separation of facts vs inference.
- **Stop Condition / Limitation**: Zero downloading or redistribution of stolen victim files (`ETHICS.md`).
