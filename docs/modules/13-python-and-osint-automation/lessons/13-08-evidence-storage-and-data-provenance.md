# Chapter 13-08: Content-Addressed Storage & Custody Trails

- **Alignment**: `GOSI-OBJ-03` (`SEC497-S5-03` automation triage foundations + Supplementary Engineering Specialization)
- **Execution Mode**: `Local processing` (`<= 8 GB RAM`, stdlib + SQLite + `.venv`)

![Architecture](../assets/evidence-cas-custody.svg)

## Engineering Walkthrough & Architecture

`osint_atlas.evidence_cas` (`osint-cas`) hashes raw acquisitions (`SHA-256`), writes read-only (`0444`) deduplicated blobs into `objects/aa/bb/<sha256>`, and appends tamper-evident actions to `chain_of_custody.jsonl`. Remember: matching a recorded SHA-256 proves byte stability after ingestion—it NEVER proves original truthfulness or court admissibility automatically.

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
