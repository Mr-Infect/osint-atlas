# Instructor Solution — CAP-P3-01

## End-to-End Reproducible Execution (`Local processing`)
```bash
# 1. Setup workspace
.venv/bin/python 16-capstone-investigations/capstone-phase-03-intelligence-data-pipeline/scripts/setup_lab.py

# 2. Run automated reference verification pipeline (executes ephemeral local HTTP server, collection, cleaning, ER, SOCMINT, manifest verification & report output)
.venv/bin/python 16-capstone-investigations/capstone-phase-03-intelligence-data-pipeline/scripts/verify_lab.py
```

## Valid Alternative Approaches
- Replacing `osint-csv-clean` + Python script joins with `DuckDB` SQL joins over `identities_raw.csv` + extracted API JSONL (`04-11`), so long as normalization precedes deduplication and raw SHA-256 provenance is maintained.
- Visualizing `social_graph.graphml` inside **Gephi** or **Cytoscape** filtered by `edge_type=repost` vs `reply` before presenting cluster briefings.
- Running threshold sweeps (`0.72` vs `0.85`) inside `osint-resolve` rather than relying on a single hardcoded threshold.

## Reference Findings Summary
1. **Corporate Status Discrepancy Resolved (`High Confidence`)**: Cached 2022 administrative filing delay was cleared on `2023-02-14T00:00:00Z`; current verified status on `kestrel-audit.example` API v1 (`effective_utc: 2026-11-01T00:00:00Z`) is `ACTIVE_COMPLIANT`.
2. **Identity & Brand Impersonation (`High Confidence`)**: Official staff `Elena Lindqvist` (`ID-01` & `ID-02`) links bidirectionally via `/org` JSON-LD to `elena.lindqvist@kestrel-audit.example`. `ID-03` (`@nordic-foss.example`, `birth_year 1973`) is an innocent name collision explicitly excluded. `ID-04` operates deceptive lookalike domain `tender-kestrel-audit.example` registered 4 days prior and soliciting off-platform tender deposits.
3. **Narrative & Coordination Triage (`Moderate–High Confidence`)**: `#KestrelDelay` spikes coincide with batch-created accounts repeating identical template phrasing citing the resolved 2022 notice (`circular origin SOC-P01`). Meanwhile, `#KestrelTender` reflects diverse multi-year accounts, and high-betweenness node `ACCT-DESK` acted as a corrective reply bridge rather than part of the amplification cohort.
