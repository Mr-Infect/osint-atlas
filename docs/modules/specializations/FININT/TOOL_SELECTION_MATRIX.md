# FININT Tool Selection Framework

See centralized catalog at [../TOOL_CATALOG.md](../TOOL_CATALOG.md).

| Ecosystem Tool | Purpose | License / Tier | Offline Alternative Inside `.venv` |
|---|---|---|---|
| SEC EDGAR / Companies House | Official Public Corporate Filings | Public / Free | `osint-corp-norm` + offline JSON fixtures |
| GLEIF / OpenCorporates | Global LEI & Registry Index | Open / Freemium | `osint-corp-graph` |
| `osint-fin` & Pandas / SQLite | Ratio & Ownership Graph Analytics | MIT / BSD | `workspaces.finint_analyze_ratios_and_sanctions` |
| OFAC / UN Sanctions Public Lists | Screening Watchlists | Public / Open | Local normalized fuzzy + ID reviewer gate |
