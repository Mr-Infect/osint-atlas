# Tool Guide: RDAP Clients (`curl` / `nicinfo` / `osint-rdap`)

- **Official Documentation**: [IETF `RFC 7482–7484`](https://datatracker.ietf.org/doc/html/rfc7483) & [IANA RDAP Bootstrap](https://data.iana.org/rdap/) | **License**: Open Standards / MIT (`osint-rdap`) | **Verified**: `2026-12-17`
- **Interaction Tier**: `Passive collection` (HTTPS to registry API) or `Local processing` (`osint-rdap` against JSON fixtures).

## Commands & Expected Output
RDAP replaces brittle WHOIS text parsing with RESTful JSON endpoints bootstrapped via IANA:

```bash
# Local processing (offline structured JSON parser in OSINT-ATLAS):
.venv/bin/osint-rdap 08-network-and-infrastructure-osint/datasets/synthetic_infra/rdap_records.json

# External network request (read-only official RDAP query on reserved domain):
curl -sSL -H "Accept: application/rdap+json" https://rdap.org/domain/example.org | jq '{ldhName, status, events}'
```

## Interpretation & Limitations
Inspect `events` (`registration`, `last changed`, `expiration`), `status` (`clientTransferProhibited` vs `serverHold`), and `entities` (`registrar` vs `"redacted for privacy"`). Respect HTTP `429 Retry-After` throttling and recognize that RIR IP contact addresses indicate *administrative stewardship*, not physical server rooms (`08-08`, `LAB-08-03`).
