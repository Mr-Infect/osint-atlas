# SOP-DW-15: Sensitive Material Handling and Escalation

- **Purpose**: Execute mandatory Stop Conditions, preservation quarantine, legal escalation, and scheduled data purge upon encountering restricted/unlawful data.
- **Scope & Authorization**: Authorized internal security/OSINT scope only (`ETHICS.md`).
- **Prerequisites**: Clear incident response & legal counsel contact matrix.
- **Recommended Tools**: `mktemp quarantine + manifest audit`

## Decision Workflow

```mermaid
flowchart LR
    A["Start: SOP-DW-15"] --> B["Encounter Trigger -> HALT Collection Immediately -> Isolate VM Snapshot (If Counsel Directs) -> Escalate -> Purge Post-Closure"] --> C["Quality & Manifest Audit"]
```

## Mandatory Quality Checks & Limitations

- Verify provenance timestamps (`UTC`), `SHA-256` manifest integrity, and separation of facts vs inference.
- **Stop Condition / Limitation**: Zero redistribution, local retention violations, or personal inspection beyond immediate triage stop.
