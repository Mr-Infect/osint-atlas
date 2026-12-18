# Tool Guide: `OpenCorporates`

- **Official Documentation**: [OpenCorporates API Docs](https://api.opencorporates.com/documentation/API-Reference) | **License**: Open Database License (`ODbL` for open data sharing; commercial license required for proprietary internal scale) | **Verified**: `2026-12-17`
- **Interaction Tier**: `Passive collection` (public company registry aggregator).

## Capabilities & Investigative Value
Aggregates over 200 million statutory corporate records, officers, and company numbers across 140+ jurisdictions using unified `jurisdiction_code + company_number` identifiers cleanly (`us_de`, `gb`, `in`).

## Access Rules & Limitations
- Respect **ODbL** share-alike attribution terms; closed proprietary enrichment or bulk automation requires a paid commercial plan.
- Registry sync latency varies by state/country (days to months behind primary national registries like Companies House or SEC EDGAR); confirm critical live statuses at the source registry (`09-03`).
