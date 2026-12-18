# SOP-DW-05: Evidence Acquisition and Preservation

- **Purpose**: Acquire unmodified raw HTML/JSON/text captures with UTC acquisition timestamps, source provenance metadata, and immutable SHA-256 manifests.
- **Scope & Authorization**: Authorized internal security/OSINT scope only (`ETHICS.md`).
- **Prerequisites**: Clean collection workspace inside isolated sandbox.
- **Recommended Tools**: `osint-manifest, ArchiveBox`

## Decision Workflow

```mermaid
flowchart LR
    A["Start: SOP-DW-05"] --> B["Fetch Raw Bytes -> Write Provenance Sidecar -> Compute SHA-256 Manifest -> Verify Read-Only Storage"] --> C["Quality & Manifest Audit"]
```

## Mandatory Quality Checks & Limitations

- Verify provenance timestamps (`UTC`), `SHA-256` manifest integrity, and separation of facts vs inference.
- **Stop Condition / Limitation**: Never overwrite raw captures in place; enforce strict retention purge schedules.
