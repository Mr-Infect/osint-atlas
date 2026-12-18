# Tool Guide: `RIPEstat` Data API & Routing Telemetry

- **Official Documentation**: [RIPEstat Data API Docs](https://stat.ripe.net/docs/) | **License**: RIPE NCC Open Data Policy (client `ripestat-text` LGPL-3.0) | **Verified**: `2026-12-17`
- **Interaction Tier**: `Passive collection` (queries RIPE NCC public archive APIs, never target routers).

## Capabilities & Endpoints
RIPEstat aggregates historical and current BGP routing, RPKI validity, RIR prefix allocations, and ASN announcements worldwide via free REST JSON endpoints (`https://stat.ripe.net/data/<call>/data.json?resource=...`), requiring zero account key for low-volume queries:
- `network-info`: Current announcing ASN and covering prefix.
- `announced-prefixes`: Full list of prefixes announced by an ASN (with historical `starttime`/`endtime`).
- `rpki-validation`: Validates a `(prefix, asn)` pair against global RPKI ROAs (`valid`, `invalid_asn`, `invalid_length`, `unknown`).

```bash
# External network request (passive query against RFC 5737 doc range or public research resource):
# Local offline fixture equivalent via osint-asn:
.venv/bin/osint-asn bgp 08-network-and-infrastructure-osint/datasets/synthetic_infra/bgp_routes.json --roa 08-network-and-infrastructure-osint/datasets/synthetic_infra/rpki_roas.json
```

## Limitations & Alternatives
Subject to per-IP request throttling (`max concurrent connections` + polite backoff); commercial/high-volume automation should mirror RIS MRT dumps directly (`08-09`, `LAB-08-04`).
