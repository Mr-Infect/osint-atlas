# Module 08 Synthetic Datasets — Data Dictionary

- **License**: CC BY-SA 4.0 (`LICENSE-CONTENT`) / Synthetic Fixtures Only
- **Addressing Guarantee**: Strictly RFC 2606/6761 reserved domains (`org.example`, `*.test`, `*.example.net`) and RFC 5737/3849 documentation IP ranges (`192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`, `2001:db8::/32`). Zero live PII or real organizational targets.

## 1. `synthetic_infra/` JSON Fixtures
- `dns_records.json`: Zone answers across `A`, `AAAA`, `NS`, `MX`, `CAA`, `TXT`, `SOA`, `DNSKEY`, `RRSIG`, `CNAME` (including intentional dangling SaaS candidate `status.org.example`), `PTR`, and `SRV`.
- `historical_dns.json`: Timestamped resolution shifts isolating concurrent migration (`portal.org.example`) from multi-year VPS IP churn (`192.0.2.88` reused two years apart!).
- `rdap_records.json` & `rir_ip_rdap.json`: Standardized `RFC 7483` domain and `ARIN` IP allocation/reassignment objects including GDPR privacy notice and `server hold` flags.
- `bgp_routes.json` & `rpki_roas.json`: Synthetic collector paths demonstrating AS-path prepending and an `Invalid_ASN` hijack case (`AS64599` originating `198.51.100.128/25` against `AS64520` ROA).
- `ct_logs.json`: Paired `precert`/`leaf` entries plus a 6-domain multi-tenant CDN SAN record triggering intentional supernode warnings.
- `cloud_inventory.json`: External org assets distinguishing `dedicated_owned` vs `shared_cdn_edge` vs `third_party_saas_cname`, open admin/DB ports (`5432`), and expiring certificates (`7d`).
- `http_responses.json`: Reverse-proxy response header bundle (`Via`, `Strict-Transport-Security`, `Content-Security-Policy`).

## 2. `synthetic_certs/`
Real X.509 RSA-2048 certificates generated offline via OpenSSL without retaining private keys (`root_ca.pem` -> `intermediate_ca.pem` -> `leaf_portal.pem` and multi-tenant `leaf_multitenant_cdn.pem`).

## 3. `synthetic_emails/`
Harmless `.eml` RFC 5322 captures demonstrating unaligned spoofing (`notice_impersonation.eml` with injected forged pre-boundary clock jump + `Reply-To` mismatch) and clean forwarded DKIM/ARC survival (`legitimate_forwarded.eml`).
