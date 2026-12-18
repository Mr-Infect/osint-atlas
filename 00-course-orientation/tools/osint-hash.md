# Tool Guide: `osint-hash`

- **Tool Name**: `osint-hash` (`tools/osint_atlas/evidence_hash.py`)
- **Purpose**: Computes streaming cryptographic digests (`SHA-256`, `SHA-512`, `BLAKE2b`) and verifies checksum or JSON manifests for local evidence files.
- **Official Repository**: OSINT-ATLAS (`tools/osint_atlas/evidence_hash.py`)
- **License**: MIT (`LICENSE-CODE`)
- **Maintenance Status**: Active (maintained within OSINT-ATLAS)
- **Supported Operating Systems**: Linux, macOS, Windows (WSL2 / native Python >= 3.10)
- **Architecture & Internal Working Principles**: Streams files in 64 KiB binary chunks into Python's `hashlib` so multi-gigabyte disk images or archives can be hashed without exceeding 4 GB RAM limits. Never opens files for writing and does not mutate permissions.
- **Installation**: Installed automatically via `pip install -e .` into `.venv`.
- **Command Syntax**:
  - `osint-hash <target> [-a {sha256,sha512,blake2b}] [-r] [--json]`
  - `osint-hash --verify <manifest> [--base-dir <dir>] [--json]`
- **Important Parameters**:
  - `-a, --algorithm`: Digest algorithm (`sha256` default).
  - `-r, --recursive`: Traverse subdirectories deterministically sorted by path.
  - `--verify`: Validates files against a JSON manifest or `SHA256SUMS` file; exits `0` if all match, `2` on mismatch/missing, `1` on input error.
- **Basic Example (`Local processing` | `Read-only`)**:
  ```bash
  .venv/bin/osint-hash README.md
  ```
- **Intermediate Example (`Local processing` | `Read-only`)**:
  ```bash
  .venv/bin/osint-hash 00-course-orientation/labs/lab-00-01-research-workspace-and-hash-verification/fixtures -r --json
  ```
- **Common Errors & Troubleshooting**:
  - Exit code `1` (`Path is not a regular file`): Pass `-r` when targeting a directory.
  - Exit code `2` (`MISMATCH` or `MISSING`): Evidence file was modified, truncated, or moved relative to `--base-dir`.
- **Limitations & When NOT to Use**: Proves file integrity *since hashing*; does not prove authenticity of remote servers before download. Do not use MD5/SHA-1 for evidentiary integrity due to collision attacks.
- **Free Alternatives**: `sha256sum` (GNU Coreutils), `shasum -a 256` (macOS), `Get-FileHash` (PowerShell).
- **Associated Labs & Objectives**: `lab-00-01`, `lab-00-02` | `GOSI-OBJ-01`, `GOSI-OBJ-02`.
- **References**: Python `hashlib` docs (<https://docs.python.org/3/library/hashlib.html>, accessed 2026-12-16); NIST SP 800-86.
- **Last Verified Date**: `2026-12-16`
