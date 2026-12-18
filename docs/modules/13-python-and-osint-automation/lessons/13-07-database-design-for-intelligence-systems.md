# Chapter 13-07: Intelligence Database & Migration Engineering

- **Alignment**: `GOSI-OBJ-03` (`SEC497-S5-03` automation triage foundations + Supplementary Engineering Specialization)
- **Execution Mode**: `Local processing` (`<= 8 GB RAM`, stdlib + SQLite + `.venv`)

![Architecture](../assets/database-er-diagram.svg)

## Engineering Walkthrough & Architecture

`osint_atlas.intel_db` stores investigations cleanly in zero-setup SQLite (`WAL` journaling, `PRAGMA foreign_keys = ON`, indexed foreign keys, parameterized `?` queries) across 12 unified tables tracked via `schema_migrations`: `cases`, `sources`, `evidence_objects`, `observations`, `entities` (with `entity_merge_audit`), `relationships`, `events`, `indicators`, `hypotheses`, `assessments`, `reports`, and `audit_events`.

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
