# SOP-DW-13: Intelligence Monitoring and Alert Triage

- **Purpose**: Operate scheduled allowlist collectors, deduplicate repeat alerts, suppress known noise, and escalate verified hits to human analysts.
- **Scope & Authorization**: Authorized internal security/OSINT scope only (`ETHICS.md`).
- **Prerequisites**: Allowlisted feed list + watch keywords/domains.
- **Recommended Tools**: `osint-dw-monitor`

## Decision Workflow

```mermaid
flowchart LR
    A["Start: SOP-DW-13"] --> B["Ingest Feeds -> Hash & Deduplicate -> Score Watch-Domain Priority -> Route High Priority to Human Review"] --> C["Quality & Manifest Audit"]
```

## Mandatory Quality Checks & Limitations

- Verify provenance timestamps (`UTC`), `SHA-256` manifest integrity, and separation of facts vs inference.
- **Stop Condition / Limitation**: Never run autonomous blocking rules on raw dark web chatter without human triage.
