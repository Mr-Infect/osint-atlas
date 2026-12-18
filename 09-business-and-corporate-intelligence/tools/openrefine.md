# Tool Guide: `OpenRefine`

- **Official Documentation**: [OpenRefine User Manual](https://openrefine.org/docs) | **License**: BSD-3-Clause | **Verified**: `2026-12-17`
- **Interaction Tier**: `Local processing` (desktop browser UI running strictly on `127.0.0.1`).

## Corporate OSINT Value
OpenRefine clusters messy exported procurement CSVs and registry dumps (`"Harbor Freight Ltd."`, `"Harbor Freight Limited"`, `"HARBOR FREIGHT LTD"`) via deterministic key-collision and n-gram fingerprinting without overwriting raw source files (`04-10`, `09-06`).

## Lightweight Stdlib Equivalent
Students running minimal CLI environments can use `.venv/bin/osint-corp-norm` directly for reproducible JSON/CSV normalization and legal-suffix clustering.
