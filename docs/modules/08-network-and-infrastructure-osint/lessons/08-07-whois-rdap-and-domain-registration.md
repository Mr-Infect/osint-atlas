# Lesson 08-07: WHOIS, RDAP, and Domain Registration

**Lesson ID:** `08-07` | **Estimated Study Duration:** 95 minutes | **Prerequisites:** `08-04`, `08-06` | **GOSI Alignment:** `GOSI-OBJ-03`, `GOSI-OBJ-05`

## Learning Objectives
1. Explain the ICANN Registry–Registrar–Registrant operational hierarchy and the transition from plain-text WHOIS (`RFC 3912`) to `RDAP` (`RFC 7480–7484`).
2. Parse structured RDAP JSON entities, `events` (`registration`, `expiration`, `last changed`), and EPP domain status codes.
3. Assess attribution limits introduced by GDPR redaction, privacy/proxy services, and dropped-domain re-registrations.

---

## 1. Domain Registration Ecosystem & Why RDAP Replaced WHOIS
Every generic (`gTLD`, e.g., `.com`, `.org`) and country-code (`ccTLD`) domain traverses three institutional actors:
- **Registry Operator** (`Verisign`, `PIR`, regional ccTLD NICs): Maintains the authoritative TLD zone file and master registry ledger.
- **Registrar** (`Namecheap`, `Tucows`, corporate registrars): Accredited retail storefront managing billing, nameserver updates, and customer registration records.
- **Registrant**: The individual or organization leasing the domain name.

For decades, investigators ran plain-text port `43/TCP` **WHOIS (`RFC 3912`)** queries (`whois example.org`), facing inconsistent free-text formatting across hundreds of registrars, poor internationalization, no standardized error status, and unencrypted transport. **RDAP (`Registration Data Access Protocol`, `RFC 7482–7483`)** modernizes registration lookups over **HTTPS (`GET /domain/example.org`)**, returning standardized **JSON** with IANA bootstrap discovery (`https://data.iana.org/rdap/dns.json`), `UTF-8` jCard contact formatting, HTTP status/rate-limit codes (`429`), and explicit **tiered privacy redaction tags**.

## 2. Reading RDAP JSON Structures & EPP Status Codes

```json
{
  "objectClassName": "domain",
  "ldhName": "PORTAL.ORG.EXAMPLE",
  "status": ["client transfer prohibited", "client delete prohibited"],
  "events": [
    {"eventAction": "registration", "eventDate": "2021-04-12T08:15:00Z"},
    {"eventAction": "last changed", "eventDate": "2026-10-02T14:22:10Z"},
    {"eventAction": "expiration", "eventDate": "2027-04-12T08:15:00Z"}
  ],
  "entities": [{"roles": ["registrar"], "vcardArray": ["vcard", [["fn", {}, "text", "Example Registrar Inc."]]]}]
}
```

### Critical ICANN EPP Status Codes (`RFC 5731`)
- **`clientTransferProhibited` / `clientUpdateProhibited` / `clientDeleteProhibited`**: Normal defensive registrar locks preventing unauthorized transfers or hijacking.
- **`clientHold` / `serverHold`**: Domain suspended from DNS resolution (`NS` records pulled from TLD parent zone!)—frequently caused by expired verification, billing failure, or **abuse/phishing takedown**.
- **`pendingDelete` / `redemptionPeriod`**: Expired domain grace window prior to public release; watch closely for *drop-catching* ownership changes!

## 3. Practical Inspection (`Local processing` + External Reference)

```bash
# Local processing: parse offline RDAP JSON fixtures without external network emissions
.venv/bin/osint-rdap 08-network-and-infrastructure-osint/datasets/synthetic_infra/rdap_records.json

# External network request (read-only RDAP lookup against authoritative bootstrap server):
curl -sS -L -H "Accept: application/rdap+json" https://rdap.org/domain/example.org | jq '{ldhName, status, events}'
```

## 4. Attribution Limits: GDPR Redaction & Registration Privacy
Following GDPR (2018) and ICANN temporary specifications, most public gTLD RDAP outputs omit personal registrant names, emails, and street addresses (`"redacted for privacy"` or proxy shield entities).
- **What Remains Reliable**: Exact `registration` vs `last changed` vs `expiration` dates, hosting registrar (`IANA ID`), `status` flags, `nameservers`, and `DNSSEC` delegation flags.
- **Common Mistake**: Assuming `Registrant Organization: Domains By Proxy` links two unrelated customers who both bought standard privacy protection from the same registrar!
- **Historical Caveat**: Commercial historic WHOIS archives capture pre-2018 snapshots, but domains frequently expire and change owners—always confirm continuity across `last changed` dates and passive DNS before attributing older WHOIS records to present operators.

## 5. Key Takeaways & References
- `RDAP` delivers structured JSON over HTTPS (`Accept: application/rdap+json`) replacing brittle text-scraping of legacy `WHOIS`. Always check `status` (`serverHold` vs `clientTransferProhibited`) and `registration` timestamps for freshly minted lookalike domains.
- IETF `RFC 7483` (JSON Responses for RDAP): [https://datatracker.ietf.org/doc/html/rfc7483](https://datatracker.ietf.org/doc/html/rfc7483) & ICANN EPP Status Codes: [https://www.icann.org/epp](https://www.icann.org/epp)
- **Next Lesson:** [08-08: Internet Registries and IP Allocation](08-08-internet-registries-and-ip-allocation.md)
