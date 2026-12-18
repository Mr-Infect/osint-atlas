# SOP-DW-06: PGP Signature Verification

- **Purpose**: Verify OpenPGP clear-signed or detached claims inside ephemeral temporary `GNUPGHOME` directories checking full 40-hex fingerprints.
- **Scope & Authorization**: Authorized internal security/OSINT scope only (`ETHICS.md`).
- **Prerequisites**: Installed `/usr/bin/gpg` (`GnuPG`) + candidate `.asc`/`.sig`.
- **Recommended Tools**: `gpg, osint-dw-pgp`

## Decision Workflow

```mermaid
flowchart LR
    A["Start: SOP-DW-06"] --> B["Create `mktemp -d` GNUPGHOME -> Import Public Key -> Verify 40-Hex Fingerprint -> Check Signature + Revocation -> Wipe Temp Keyring"] --> C["Quality & Manifest Audit"]
```

## Mandatory Quality Checks & Limitations

- Verify provenance timestamps (`UTC`), `SHA-256` manifest integrity, and separation of facts vs inference.
- **Stop Condition / Limitation**: Remember intact signature confirms private-key continuity ONLY, never legal human identity.
