# Lesson 10-16: PGP, Digital Signatures, and Source Verification

**Lesson ID:** `10-16` | **Estimated Study Duration:** 110 minutes | **Prerequisites:** `02-11`, `10-15` | **Classification:** Certification Core (`GOSI-OBJ-02`, `SEC497-S3-02`, `SEC497-S5-04`)

## Learning Objectives
1. Explain **OpenPGP (`RFC 4880` / `RFC 9580`)** asymmetric keypairs, hybrid encryption (symmetric session key wrapped per recipient), detached vs. clear-signed messages, expiration, and revocation certificates.
2. Execute isolated GnuPG (`gpg`) workflows inside temporary `GNUPGHOME` directories cleanly (generating disposable lab keys, verifying full 40-hex fingerprints, encrypting/decrypting lab notes, and flagging 1-byte tampered text).
3. Explain accurately what cryptographic key continuity proves—and why it **never** proves a signer's real-world government identity without independent out-of-band confirmation.

---

## 1. OpenPGP Cryptographic Architecture
Because dark web handles (`@AliasX`) copy cleanly in seconds across clone portals (`10-13`), investigators rely on **OpenPGP (`GnuPG`)** mathematical signatures to confirm whether a statement issued today stems from the same cryptographic secret key active two years ago:

![OpenPGP Signature and Key Continuity](../assets/openpgp-signing-and-key-continuity.svg)

- **Master Signing Key vs. Encryption Subkey**: Best practice binds an offline primary certifying key (`C`/`S`) alongside separate encryption (`E`) and daily signing subkeys.
- **Hybrid Encryption**: OpenPGP generates a fresh symmetric session key (`AES-256`) to encrypt arbitrarily large files quickly, then wraps *only that short session key* asymmetrically under the recipient's RSA/Ed25519/Curve25519 public key.
- **Cleartext (`--clearsign`) vs. Detached (`--detach-sign`) Signatures**: Clear-signing wraps human-readable UTF-8 text with ASCII armor (`-----BEGIN PGP SIGNED MESSAGE-----`); detached signatures create a tiny `.sig`/`.asc` sidecar leaving original binary files (`tar.gz`, JSON, manifests) untouched!
- **Full 40-Hex Fingerprints Mandatory (`Never Short 8-Hex Key IDs!`)**: Legacy 32-bit `0xDEADBEEF` short Key IDs suffer trivial cryptographic collision spoofing (`Evil32` demonstrations). Always inspect and match the **full 40-character hexadecimal SHA-1/SHA-256 primary key fingerprint**!

## 2. Isolated Disposable `GNUPGHOME` Command Workflow (`Local processing`, Tested with Host `/usr/bin/gpg`)

```bash
# Local processing: clean isolated disposable GnuPG workspace (NEVER pollute default ~/.gnupg)
LAB_GPG=$(mktemp -d) && chmod 700 "$LAB_GPG"
export GNUPGHOME="$LAB_GPG"

# 1. Inspect fingerprints of an exported public key BEFORE trusting
gpg --show-keys --with-fingerprint public_lab_key.asc

# 2. Import public key into isolated sandbox & verify signed claim
gpg --import public_lab_key.asc
gpg --verify announcement.txt.asc announcement.txt

# 3. Always destroy temporary private test key material upon lab completion
rm -rf "$LAB_GPG"
```

## 3. Trust Boundaries: Key Continuity vs. Legal Identity
- **Key Revocation & Expiration**: A verified signature stamped *after* key expiration or a published revocation certificate (`revocation_cert.asc`) signals potential key compromise—investigate continuity cautiously!
- **Key Continuity Rule (`Trust On First Use / TOFU`)**: Suppose an anonymous public-interest whistleblower publishes leaks consistently under key fingerprint `A1B2...F9` since 2023. If a 2026 extortion portal suddenly drops claims signed by an unlinked `NEW` key while claiming `"we rotated keys because trust us"`, treat continuity as **unconfirmed** until signed cryptographically by the *old* primary key! Conversely, even an intact signature only proves key possession—keys can be sold, shared across affiliates, or compromised.

## 4. References & Next Steps
- GnuPG Official Documentation ([https://gnupg.org/documentation/](https://gnupg.org/documentation/)) & IETF `RFC 9580` (`OpenPGP`).
- **Next Lesson:** [10-17: Cybercrime Ecosystem and Economic Models](10-17-cybercrime-ecosystem-and-economic-models.md)
