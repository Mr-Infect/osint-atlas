# Methodology: Evidence Security Management

1. **Preserve Read-Only Originals**: Place raw acquisitions in `evidence/raw/` (`chmod -R a-w evidence/raw` when working locally).
2. **Generate Manifest**: Run `osint-manifest create` to record SHA-256 digests and byte sizes.
3. **Sign & Encrypt**: Sign `manifest.json` (`gpg --detach-sign --armor`) and wrap `evidence.tar.gz` with `gpg --symmetric --cipher-algo AES256`.
4. **Redact Derived Outputs**: Strip EXIF/tEXt/PDF metadata on outgoing reports (`osint-redact` / `exiftool -all=` + PDF linearization).
5. **Purge Working Copies**: Clean temporary unencrypted directories (`CLEANUP.md`) and revert VM snapshot on case closure.
