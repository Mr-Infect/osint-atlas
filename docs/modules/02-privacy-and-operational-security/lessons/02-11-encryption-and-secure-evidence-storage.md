# Lesson 02-11: Encryption and Secure Evidence Storage

- **Lesson ID**: `02-11`
- **Estimated Study Duration**: 120 minutes
- **Prerequisites**: [`02-10`](02-10-canary-tokens-and-tracking-mechanisms.md)

## 1. Why Evidence Security Matters After Collection

OSINT evidence loses value—or creates legal and safety liabilities—if it is altered after acquisition (**integrity failure**) or leaked from an unencrypted laptop or cloud-synced folder (**confidentiality failure**). Encryption at rest, cryptographic hashing, and digital signatures work together to solve distinct problems: **Confidentiality**, **Integrity**, and **Authenticity / Non-Repudiation**.

## 2. Internal Working Principles

### A. Cryptographic Hashing (`SHA-256`) vs. Encryption (`AES-256` / `OpenPGP`)
- **Hashing (`osint-hash`, `sha256sum`)**: One-way fixed-size fingerprint. Anyone with the file can recompute the hash to verify **integrity**, *not* confidentiality.
- **Symmetric Encryption (`gpg --symmetric --cipher-algo AES256`)**: Uses one shared passphrase/key to encrypt and decrypt locally. Ideal for encrypting local evidence archives when only you or a teammate sharing a passphrase need access.
- **Asymmetric Encryption (`OpenPGP` RSA / Ed25519+Curve25519)**: Uses a **public key** (freely shared so anyone can encrypt *to* you or verify *your* signature) and a **private key** (kept secret and passphrase-protected).
- **Digital Signatures (`gpg --detach-sign --armor`)**: Signs the hash of a manifest or report using your **private key**, proving *who* produced the manifest and that it has not changed since signing.

```mermaid
flowchart LR
    RAW["Raw Evidence Folder"] -->|"osint-manifest create"| MAN["manifest.json (SHA-256 of every file)"]
    RAW -->|"tar -czf"| TAR["evidence.tar.gz"]
    TAR -->|"gpg --symmetric --cipher-algo AES256"| ENC["evidence.tar.gz.gpg (Confidentiality at Rest)"]
    MAN -->|"gpg --detach-sign --armor"| SIG["manifest.json.asc (Authenticity + Integrity)"]
```
*Caption: Combined Integrity, Confidentiality, and Signature Workflow for OSINT Evidence (original diagram).*

### B. Full-Disk Encryption & Password Vaulting (**KeePassXC**)
- Always enable OS-level **Full-Disk Encryption** (LUKS on Linux, FileVault on macOS, BitLocker on Windows) on research laptops and VMs.
- Store research account credentials, API tokens, and GnuPG passphrases inside a local **KeePassXC** (`.kdbx`) encrypted database backed by Argon2id key derivation and AES-256/ChaCha20—**never** inside plaintext `.txt` files or cloud-synced browser password managers!

## 3. Practical Commands & Output Interpretation (`Local processing`)

Create an encrypted archive and detached signature cleanly using **GnuPG** (`gpg`):

```bash
# Label: Local processing | Environment modification (writes .gpg file)
# Symmetrically encrypt a packaged evidence archive using AES-256 (batch/scriptable or interactive passphrase)
gpg --symmetric --cipher-algo AES256 --output evidence.tar.gz.gpg evidence.tar.gz
```
```bash
# Label: Local processing | Read-only (decrypts to stdout/file for verification)
gpg --decrypt --output recovered.tar.gz evidence.tar.gz.gpg
```
And for detached ASCII-armored signatures (with an asymmetric signing key):
```bash
# Label: Local processing | Environment modification
gpg --detach-sign --armor manifest.json
# Verify later:
# Label: Local processing | Read-only
gpg --verify manifest.json.asc manifest.json
```
Expected verification output includes `gpg: Good signature from "..."`. Always check that the **signing fingerprint** matches the trusted analyst key—not merely that *some* valid signature exists!

## 4. Common Mistakes, Limitations & Troubleshooting

- **Mistake 1: Hashing *after* decrypting without retaining the original manifest.** Keep `manifest.json` and `manifest.json.asc` alongside the encrypted archive so integrity is verifiable across storage migrations.
- **Mistake 2: Using weak passphrases on `.kdbx` or `gpg --symmetric`.** Use a 5+ random-word diceware passphrase stored safely; Argon2/S2K slows brute force, not weak dictionary words.
- **Mistake 3: Leaving decrypted copies inside `/tmp` or cloud-synced Desktop/Documents folders.** Automatically shred/delete decrypted working copies (`CLEANUP.md`) once verification finishes.
- **Limitation**: GnuPG protects files at rest and in transit; it does **not** protect plaintext buffers while actively open in memory on a compromised OS.

## 5. Ethical & Legal Boundaries

Follow local data-protection retention schedules: delete sensitive investigative evidence securely once authorized case retention expires, and never export real private PII into public repositories (`ETHICS.md`).

## 6. Practical Laboratory & Knowledge Checks

Complete [`LAB-02-06`: Encrypted Evidence Management](../labs/lab-02-06-encrypted-evidence-management/README.md) to package, hash, sign, encrypt, and verify a synthetic evidence bundle.

**Knowledge Check**:
1. What distinct security property does `gpg --detach-sign` add that `sha256sum` alone cannot provide?
2. Why should research credentials live in KeePassXC (`.kdbx`) rather than the research browser's built-in password sync?
3. What is the difference between symmetric and asymmetric encryption in GnuPG?

## 7. References

1. GnuPG Official Manuals (<https://www.gnupg.org/documentation/index.html>, accessed 2026-12-16; GNU GPL v3+).
2. KeePassXC User Guide (<https://keepassxc.org/docs/>, accessed 2026-12-16; GNU GPL v3+).
3. NIST SP 800-86 (<https://csrc.nist.gov/pubs/sp/800/86/final>, accessed 2026-12-16).

**Next Lesson**: [`02-12`: Research Account and Data Management](02-12-research-account-and-data-management.md)
