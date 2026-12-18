# Tool Guide: `crt.sh` (Sectigo Certificate Transparency Search)

- **Official Documentation**: [crt.sh Public Web & Postgres/JSON Interface](https://crt.sh/) | **License**: Free Public Web Service (Sectigo) | **Verified**: `2026-12-17`
- **Interaction Tier**: `Passive collection` (third-party public CT PostgreSQL aggregator).

## Usage & Filtering Rules
Querying `https://crt.sh/?q=%25.example.org&output=json` returns publicly logged X.509 certificate entries matching `%.example.org` without sending a single DNS or HTTPS packet to `example.org`.

## Key Interpretation Rules & Caveats
1. **Deduplicate Precertificates (`Leaf` vs `PreCert`)**: Group rows by `serial_number` and issuer CA before counting certificates.
2. **Multi-Tenant CDN Warnings**: Certificates listing dozens of unrelated domains share an edge CDN node, *not* shared corporate ownership (`08-11`).
3. **Heavy Load / 503 Rate Limits**: Avoid scripting tight loops against `crt.sh`; add explicit backoff or test offline with `.venv/bin/osint-ct` (`LAB-08-06`).
