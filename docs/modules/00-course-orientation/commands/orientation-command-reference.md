# Module 00: Orientation Command Reference

Every command below is labeled by operational impact.

| Action Label | Meaning |
|---|---|
| `Read-only` | Inspects files or system state without modifying data |
| `Local processing` | Operates entirely offline on local files |
| `Environment modification` | Installs packages, creates directories, or writes local commits |
| `External network request` | Transmits packets outside the local system (none required in Module 00) |

## 1. Environment & Filesystem Inspection
```bash
# Label: Local processing | Read-only
# Purpose: Confirm working directory and free RAM before heavy tasks
pwd && free -h
```

## 2. Cryptographic Evidence Hashing
```bash
# Label: Local processing | Read-only
# Purpose: Compute SHA-256 hash of a single evidence artifact
.venv/bin/osint-hash evidence/sample.txt

# Label: Local processing | Environment modification (creates manifest.json)
# Purpose: Generate full case manifest
.venv/bin/osint-manifest create ./evidence --case-id "CASE-001" --collector "student"

# Label: Local processing | Read-only
# Purpose: Verify integrity of all artifacts in manifest.json
.venv/bin/osint-manifest verify ./evidence/manifest.json
```
- **Failure Modes**: Non-zero exit code `2` means a file was altered or deleted after acquisition; stop analysis and inspect backup copies.

## 3. Safe Metadata Inspection
```bash
# Label: Local processing | Read-only
# Purpose: Detect magic-byte format, size, SHA-256, and extension mismatches
.venv/bin/osint-meta ./evidence -r --json
```
