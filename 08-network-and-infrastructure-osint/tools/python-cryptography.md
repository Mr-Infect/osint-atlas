# Tool Guide: Python `cryptography` (X.509 Extension)

- **Official Documentation**: [PyCA `cryptography` X.509 Docs](https://cryptography.io/en/latest/x509/) | **License**: Apache-2.0 / BSD-3-Clause | **Verified**: `2026-12-17`
- **Interaction Tier**: `Local processing` (Optional heavy dependency; OSINT-ATLAS provides zero-dependency `.venv/bin/osint-x509` backed by `/usr/bin/openssl` for full PEM/chain/SAN inspection cleanly!).

## Purpose & Key Concepts
PyCA `cryptography.x509` exposes structured Python objects for DER/PEM certificates (`load_pem_x509_certificate`), Subject/Issuer OIDs, `SubjectAlternativeName` DNS lists, `not_valid_before_utc`, and ASN.1 extensions (`08-10`).

## Limitations & Lightweight Alternative
Compiled Rust/C wheels in `cryptography` are unnecessary inside constrained 4 GB student sandboxes when `/usr/bin/openssl x509` + `.venv/bin/osint-x509` deliver exact structured SAN, Serial, Issuer, Fingerprint, and Chain verification offline (`LAB-08-05`).
