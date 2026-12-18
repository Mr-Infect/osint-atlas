# SOP-DW-02: Authorized Research Environment Preparation

- **Purpose**: Configure hardened disposable VM/container snapshots, Tor Browser Safest mode, isolated temporary GNUPGHOME, and network egress rules.
- **Scope & Authorization**: Authorized internal security/OSINT scope only (`ETHICS.md`).
- **Prerequisites**: Clean VM baseline snapshot (`4-8 GB` lightweight profile supported).
- **Recommended Tools**: `Tor Browser (`Safest`), Docker / venv`

## Decision Workflow

```mermaid
flowchart LR
    A["Start: SOP-DW-02"] --> B["Verify Snapshot Clean -> Enforce Host Egress Block / Local Lab -> Verify JS Disabled -> Launch Collection"] --> C["Quality & Manifest Audit"]
```

## Mandatory Quality Checks & Limitations

- Verify provenance timestamps (`UTC`), `SHA-256` manifest integrity, and separation of facts vs inference.
- **Stop Condition / Limitation**: Never store personal credentials, real SSH keys, or persistent client cookies inside research VMs.
