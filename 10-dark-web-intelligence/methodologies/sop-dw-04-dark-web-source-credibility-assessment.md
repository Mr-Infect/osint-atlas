# SOP-DW-04: Dark Web Source Credibility Assessment

- **Purpose**: Apply Admiralty Reliability (`A–F`) and Credibility (`1–6`) grading to anonymous posts, extortion claims, and secondary feeds.
- **Scope & Authorization**: Authorized internal security/OSINT scope only (`ETHICS.md`).
- **Prerequisites**: Raw preserved artifact (`SHA-256` hashed).
- **Recommended Tools**: `osint-dw-forum`

## Decision Workflow

```mermaid
flowchart LR
    A["Start: SOP-DW-04"] --> B["Separate Primary vs Re-syndicated -> Check Sockpuppet/Time Gaps -> Test Corroboration -> Assign Admiralty Code"] --> C["Quality & Manifest Audit"]
```

## Mandatory Quality Checks & Limitations

- Verify provenance timestamps (`UTC`), `SHA-256` manifest integrity, and separation of facts vs inference.
- **Stop Condition / Limitation**: Never treat anonymous forum boasts or extortion counts as verified breaches without primary corroboration.
