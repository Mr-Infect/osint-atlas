# SOP-DW-11: STIX Intelligence Production

- **Purpose**: Serialize vetted actors, indicators, ATT&CK patterns, relationships, and `TLP` markings into validated OASIS STIX 2.1 JSON bundles.
- **Scope & Authorization**: Authorized internal security/OSINT scope only (`ETHICS.md`).
- **Prerequisites**: Validated indicators + explicit `TLP` dissemination rating.
- **Recommended Tools**: `osint-dw-stix`

## Decision Workflow

```mermaid
flowchart LR
    A["Start: SOP-DW-11"] --> B["Map SDO/SCO Types -> Link SRO (`uses`/`indicates`) -> Attach TLP Marking -> Validate Bundle Schema"] --> C["Quality & Manifest Audit"]
```

## Mandatory Quality Checks & Limitations

- Verify provenance timestamps (`UTC`), `SHA-256` manifest integrity, and separation of facts vs inference.
- **Stop Condition / Limitation**: Ensure every `indicator` carries strict `valid_from` bounds and STIX patterning syntax.
