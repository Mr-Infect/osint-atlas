# Chapter 13-12: Local Intelligence Workbench Service API

- **Alignment**: `GOSI-OBJ-03` (`SEC497-S5-03` automation triage foundations + Supplementary Engineering Specialization)
- **Execution Mode**: `Local processing` (`<= 8 GB RAM`, stdlib + SQLite + `.venv`)

![Architecture](../assets/http-api-architecture.svg)

## Engineering Walkthrough & Architecture

`osint_atlas.workbench_server` exposes clean RESTful endpoints (`/api/health`, `/api/cases`, `/api/sources`, `/api/evidence`, `/api/entities`, `/api/relationships`, `/api/timeline`, `/api/indicators`, `/api/ach`, `/api/findings`, `/api/reports`, `/api/search`, `/api/audit`, plus OpenAPI spec `/openapi.json`) bound safely to `127.0.0.1` by default, rejecting >1 MB request bodies and requiring bearer token auth if non-local configuration is ever enabled.

## Commands & Verification (`Local processing`)

```bash
.venv/bin/osint-db --db lab-work/demo.sqlite migrate
.venv/bin/osint-run-pipeline 12-intelligence-analysis-and-reporting/datasets/m12_sources.json --case-id DEMO
.venv/bin/osint-corpus "anon_paste_W" --db lab-work/atlas_intel.sqlite
```

## Security & Legal Guardrails
- Never fetch external non-allowlisted URLs automatically, bypass CAPTCHAs, execute evidence scripts, or deserialize untrusted pickles.

## Authoritative References
- [Module 13 Sources](../references/SOURCES.md)
