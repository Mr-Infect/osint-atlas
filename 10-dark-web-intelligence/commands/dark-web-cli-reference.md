# Module 10 — Dark Web & CTI Command Reference (`Local processing` Priority)

```bash
# 1. Disposable isolated GnuPG home signature verification (SOP-DW-06, LAB-10-07)
LAB_GPG=$(mktemp -d) && chmod 700 "$LAB_GPG"
GNUPGHOME="$LAB_GPG" gpg --import public_key.asc
GNUPGHOME="$LAB_GPG" gpg --with-fingerprint --list-keys
GNUPGHOME="$LAB_GPG" gpg --verify signed_notice.txt.asc signed_notice.txt
rm -rf "$LAB_GPG"

# 2. Local safe collector + indicator extraction + STIX 2.1 validation + chain graph
.venv/bin/osint-dw-collect --source 10-dark-web-intelligence/cyber-range/datasets/search_index.json --query "riverwatch"
.venv/bin/osint-dw-forum 10-dark-web-intelligence/datasets/synthetic_forum.json
.venv/bin/osint-dw-ioc 10-dark-web-intelligence/datasets/synthetic_advisories.json
.venv/bin/osint-dw-stix validate 10-dark-web-intelligence/datasets/synthetic_stix_bundle.json
.venv/bin/osint-dw-chain 10-dark-web-intelligence/datasets/synthetic_blockchain.json
.venv/bin/osint-dw-monitor --feeds 10-dark-web-intelligence/datasets/synthetic_advisories.json --watch-domain riverwatch.example
```
