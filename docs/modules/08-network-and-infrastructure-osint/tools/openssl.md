# Tool Guide: `OpenSSL` (`x509`, `verify`, `s_client`)

- **Official Documentation**: [OpenSSL 3.x Manual](https://docs.openssl.org/) | **License**: Apache-2.0 | **Verified**: `2026-12-17`
- **Interaction Tier**: `Local processing` (`x509`, `verify`, `dgst`) OR `Direct network interaction` (`s_client`) | **Host Status**: Installed at `/usr/bin/openssl`.

## Core Commands & Expected Outputs
```bash
# Local processing: inspect Subject, Issuer, Serial, Validity & SANs of a saved PEM file
openssl x509 -in 08-network-and-infrastructure-osint/datasets/synthetic_certs/leaf_portal.pem -noout -subject -issuer -serial -dates -ext subjectAltName

# Local processing: verify cryptographic trust chain against Root+Intermediate bundle
openssl verify -CAfile 08-network-and-infrastructure-osint/datasets/synthetic_certs/ca_chain.pem 08-network-and-infrastructure-osint/datasets/synthetic_certs/leaf_portal.pem

# External network request (benign example.org ONLY, read-only TLS handshake):
echo | openssl s_client -connect example.org:443 -servername example.org 2>/dev/null | openssl x509 -noout -subject -issuer -dates
```

## Interpretation & Limitations
Always pass `-servername <host>` with `s_client` so multi-tenant servers return the right **SNI** certificate rather than a fallback default! `DV` certificates validate hostname control only; use `osint-x509` + CT logs (`osint-ct`) for normalized JSON inventories (`LAB-08-05`).
