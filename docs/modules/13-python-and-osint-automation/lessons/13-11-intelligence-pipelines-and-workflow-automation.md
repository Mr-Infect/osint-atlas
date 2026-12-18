# Chapter 13-11: Idempotent ETL Intelligence Pipelines

- **Alignment**: `GOSI-OBJ-03` (`SEC497-S5-03` automation triage foundations + Supplementary Engineering Specialization)
- **Execution Mode**: `Local processing` (`<= 8 GB RAM`, stdlib + SQLite + `.venv`)

![Architecture](../assets/etl-pipeline.svg)

## Engineering Walkthrough & Architecture

Running `.venv/bin/osint-run-pipeline input.json --case-id CASE-01` chains `allowlisted fetch -> CAS storage -> schema validation -> deduplication -> IOC extraction -> SQLite/FTS5 persistence -> checkpoint audit` deterministically. Re-running the identical fixture deduplicates bytes cleanly (`cas_deduplicated: true`) and leaves identical normalized counts.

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
