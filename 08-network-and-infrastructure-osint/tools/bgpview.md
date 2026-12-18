# Tool Guide: `BGPView`

- **Official Documentation**: [BGPView REST API](https://bgpview.docs.apiary.io/) | **License**: Free Public API Service (No paid tier required for low-volume lookups) | **Verified**: `2026-12-17`
- **Interaction Tier**: `Passive collection` (third-party routing indexer).

## Purpose & Key Queries
`BGPView` exposes human- and JSON-friendly ASN peers, upstreams, downstreams, RIR allocations, and IXP presences via endpoints like `/asn/<asn>/peers` and `/ip/<ip>`.

## Interpretation & Operational Caveats
- Third-party API availability and rate limits fluctuate; always treat `BGPView` as convenience enrichment validated against authoritative **RIPEstat**, **RIPE RIS**, or **RouteViews** snapshots when evidence integrity matters.
- Never assume an ASN "upstream peer" listed in BGP summaries routes 100% of an organization's outbound traffic continuously (`08-09`, `LAB-08-04`).
