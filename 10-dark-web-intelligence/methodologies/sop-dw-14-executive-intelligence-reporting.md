# SOP-DW-14: Executive Intelligence Reporting

- **Purpose**: Deliver BLUF executive briefings backed by technical ATT&CK/STIX annexes separating verified evidence from open intelligence gaps.
- **Scope & Authorization**: Authorized internal security/OSINT scope only (`ETHICS.md`).
- **Prerequisites**: Peer-reviewed investigation dossier.
- **Recommended Tools**: `report-templates/`

## Decision Workflow

```mermaid
flowchart LR
    A["Start: SOP-DW-14"] --> B["Draft BLUF + Business Risk -> Attach Fact vs Inference Matrix -> Add Clear Mitigations -> Conduct Peer Audit"] --> C["Quality & Manifest Audit"]
```

## Mandatory Quality Checks & Limitations

- Verify provenance timestamps (`UTC`), `SHA-256` manifest integrity, and separation of facts vs inference.
- **Stop Condition / Limitation**: Exclude raw offensive lures, active crime links, and unredacted bystander PII.
