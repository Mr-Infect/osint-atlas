# Tool Guide: GnuPG (`gpg`)

- **Tool Name**: GNU Privacy Guard (GnuPG / `gpg`)
- **Purpose**: OpenPGP implementation for symmetric AES-256 encryption at rest, asymmetric public-key encryption, and cryptographic digital signatures verifying manifest authenticity.
- **Official Documentation**: <https://www.gnupg.org/documentation/index.html>
- **License**: GNU GPL v3+
- **Maintenance Status**: Active
- **Supported Operating Systems**: Linux, macOS, Windows (Gpg4win)
- **Architecture & Internal Working Principles**: Uses hybrid cryptography: asymmetric keys (`Ed25519`/`Cv25519` or `RSA`) wrap a random symmetric session key (`AES-256`), while detached signatures hash the payload (`SHA-256`/`SHA-512`) and sign the digest with the analyst's private key.
- **Installation (`Environment modification`)**: Preinstalled on Ubuntu/Kali; `brew install gnupg` on macOS.
- **Important Parameters**:
  - `--symmetric --cipher-algo AES256`: Password-based encryption without requiring a keypair.
  - `--detach-sign --armor`: Create ASCII-armored `.asc` signature alongside a manifest.
  - `--verify <sig> <file>`: Verify signature authenticity and file integrity.
  - `--pinentry-mode loopback`: Essential for non-interactive/headless CLI scripting.
- **Practical Commands (`Local processing`)**:
  ```bash
  # Encrypt evidence archive with AES-256
  gpg --symmetric --cipher-algo AES256 -o evidence.tar.gz.gpg evidence.tar.gz

  # Sign and verify a manifest
  gpg --detach-sign --armor manifest.json
  gpg --verify manifest.json.asc manifest.json
  ```
- **Output Interpretation**: `gpg: Good signature from "..."` confirms mathematical validity; always verify the exact **primary key fingerprint** matches the trusted signer!
- **Limitations & When NOT to Use**: Does not hide filenames inside tarballs unless wrapped inside `.tar.gz.gpg` first; never commit private keys or passphrases into repositories.
- **Free Alternatives**: `age` (simple modern encryption), OpenSSL (`openssl enc`), `minisign`.
- **Associated Labs**: `LAB-02-06` (`GOSI-OBJ-02`).
- **Last Verified Date**: `2026-12-16`
