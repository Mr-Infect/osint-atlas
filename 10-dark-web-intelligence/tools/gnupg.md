# Tool Guide: `GnuPG` (`gpg` OpenPGP Specialization Extension)

*Extends [Module 02 GnuPG Guide](../../02-privacy-and-operational-security/tools/gnupg.md) for Threat Intelligence & Key Continuity.*

- **Official Documentation**: [GnuPG User Manual](https://gnupg.org/gph/en/manual.html) | **License**: GPLv3+ | **Verified**: `2026-12-17`
- **Host Status**: Installed at `/usr/bin/gpg` | **Interaction Tier**: `Local processing`.

## Dark Web Verification Commands
```bash
# Local processing inside temporary GNUPGHOME sandbox
LAB_GPG=$(mktemp -d) && chmod 700 "$LAB_GPG"
GNUPGHOME="$LAB_GPG" gpg --import lab_author.pub.asc
GNUPGHOME="$LAB_GPG" gpg --with-fingerprint --list-keys
GNUPGHOME="$LAB_GPG" gpg --verify claim.txt.asc claim.txt
rm -rf "$LAB_GPG"
```
Verify **full 40-hex primary key fingerprints** and check key expiration/revocation before trusting continuity (`10-16`, `LAB-10-07`).
