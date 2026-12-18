# Chapter 13-05: Data Contracts & Canonical Intelligence Schemas

- **Alignment**: `GOSI-OBJ-03` (`SEC497-S5-03` automation triage foundations + Supplementary Engineering Specialization)
- **Execution Mode**: `Local processing` (`<= 8 GB RAM`, stdlib + SQLite + `.venv`)

![Architecture](../assets/data-normalization-schema.svg)

## Engineering Walkthrough & Architecture

Unchecked ad-hoc dictionaries rot rapidly across 12-module pipelines. `osint_atlas.intel_schema` validates every ingested observation against a versioned JSON Schema Draft 2020-12 contract (`record_id`, `record_type`, `source_id`, `acquired_utc`, `observed_utc`, `original_value`, `normalized_value`, `evidence_ref`, `provenance`, `validation_status`, `confidence`, `classification`, `schema_version`) without inventing missing values.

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
