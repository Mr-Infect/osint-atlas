# Case Study CS-08-02: Certificate Transparency and DNS Correlation

**Case ID:** `CS-08-02` | **Status:** Educational Synthetic Scenario | **Related Lessons:** `08-05`, `08-07`, `08-10`, `08-11`, `08-12`

## 1. Background & Intelligence Requirements
An environmental monitoring group (`org.example`) noticed two unexpected items in quarterly CT monitoring: (1) an internal-looking subdomain (`staging-api.org.example`) issued under a private-looking intermediate chain, and (2) an external freshly registered lookalike (`org-alerts-portal.test`).
- **PIR**: Determine whether `staging-api.org.example` represents an active exposed asset requiring hardening and characterize lookalike domain `org-alerts-portal.test` without probing third-party servers.

## 2. Data Sources & Analytical Sequence
- Offline exports from `ct_logs.json`, `dns_records.json`, `rdap_records.json`, `cloud_inventory.json`, and `synthetic_certs/leaf_portal.pem`.
- Parsed via `osint-ct`, `osint-x509`, `osint-rdap`, `osint-dns`, and `osint-asn inventory-audit`.

## 3. Evidence & Technical Reasoning
- **CT Deduplication (`osint-ct`)**: `raw_entries: 3` deduplicated by `(issuer, serial_number)` to `2` unique certificates (`1001A` and `9988F`). Entry `1001A` covers both `portal.org.example` and `staging-api.org.example` (`NotBefore: 2026-10-01Z`).
- **Asset Exposure (`osint-asn inventory-audit`)**: On `198.51.100.14`, `staging-api.org.example` exposes port `5432/TCP` (`PostgreSQL`) with only `7 days` remaining until TLS certificate expiry, plus `status.org.example` holds a dangling external `CNAME` (`org-status.saas-vendor.test`).
- **Lookalike RDAP Lifecycle (`osint-rdap`)**: `ORG-ALERTS-PORTAL.TEST` was registered on `2026-12-10T03:45:00Z` through a separate registrar and already carries EPP **`server hold`**, confirming registry/abuse suspension from DNS!

## 4. Alternative Explanations, Findings & Confidence
- *Alternative Explanation*: `staging-api.org.example` could be an obsolete decommissioned host—refuted by live DNS + active port metadata inside the authorized `cloud_inventory.json`.
- **Findings (`High Confidence`)**: (1) `staging-api.org.example` is an owned, active defensive exposure needing immediate firewall restriction on `5432` and ACME renewal; (2) `status.org.example` dangling CNAME requires immediate zone deletion; (3) `org-alerts-portal.test` is confirmed unauthorized lookalike infrastructure suspended via `server hold`.

## 5. Lessons Learned & References
- Pairing passive CT subdomain discovery with RDAP `status` codes and authorized inventory checks accelerates shadow-IT discovery safely without noisy brute-force DNS scans.
- IETF `RFC 9162` (`Certificate Transparency`), `RFC 5731` (`EPP`), `RFC 8659` (`CAA`).
