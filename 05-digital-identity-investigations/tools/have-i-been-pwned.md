# Tool Guide: Have I Been Pwned (HIBP API v3 & Pwned Passwords)

- **Official Documentation:** https://haveibeenpwned.com/API/v3
- **Operator / Terms:** Troy Hunt (Commercial API subscription required for `/breachedaccount` and `/breacheddomain` via `hibp-api-key` HTTP header; Pwned Passwords k-anonymity range endpoint is free and unauthenticated)
- **Maintenance Status:** Actively maintained (Last verified: `2026-12-17`)
- **Associated Module & Labs:** Module 05 (`05-11`), `LAB-05-04` (uses offline mock JSON fixtures)

## 1. Purpose & Architecture
HIBP aggregates metadata from verified and unverified public data exposures to support defensive account protection:
1. **Authorized Domain Search (`GET /api/v3/breacheddomain/{domain}`)**: Returns breaches affecting email aliases under a domain after the owner proves DNS `TXT` or HTTP verification. Requires paid `hibp-api-key` + mandatory descriptive `User-Agent` header + rate compliance.
2. **Pwned Passwords Range API (`GET https://api.pwnedpasswords.com/range/{5-hex-prefix}`)**: Privacy-preserving *k*-anonymity endpoint returning matching `35`-character `SHA-1` suffixes and prevalence counts (`Padding: true` header supported to obscure response byte length further!).

## 2. Safe Offline / Mock Demonstration Syntax
```bash
# Command Type: Local processing (queries local mock fixture matching HIBP API v3 schema; zero real credentials)
.venv/bin/python -c '
import json
mock_breaches = [
  {"Name": "SyntheticPortal2024", "BreachDate": "2024-03-15", "DataClasses": ["Email addresses", "Passwords"], "IsVerified": True},
  {"Name": "NewsletterList2021", "BreachDate": "2021-08-01", "DataClasses": ["Email addresses", "Names"], "IsVerified": True}
]
for b in mock_breaches:
    has_pw = "Passwords" in b["DataClasses"]
    print(f"{b[\"Name\"]}: date={b[\"BreachDate\"]}, creds_exposed={has_pw}")
'
```
- **In production authorized use** (`External network request`): Must pass `hibp-api-key` via environment variable (`--token-env HIBP_API_KEY`), handle HTTP `429 Too Many Requests` + `Retry-After`, and log only incident metadata (`DataClasses`, `BreachDate`), never cleartext secrets.

## 3. Limitations & When NOT to Use HIBP
- **Coverage Gap**: Absence from HIBP does **not** certify an address was never compromised—private stealer logs, corporate-only leaks, or unindexed incidents may not appear.
- **When NOT to use**: Never query personal third-party emails without organizational authorization or legal basis, and never feed HIBP hits into credential-stuffing tests.
