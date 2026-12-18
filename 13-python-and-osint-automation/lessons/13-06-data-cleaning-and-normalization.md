# Chapter 13-06: Non-Destructive Cleaning & Normalization

- **Alignment**: `GOSI-OBJ-03` (`SEC497-S5-03` automation triage foundations + Supplementary Engineering Specialization)
- **Execution Mode**: `Local processing` (`<= 8 GB RAM`, stdlib + SQLite + `.venv`)

![Architecture](../assets/data-normalization-schema.svg)

## Engineering Walkthrough & Architecture

Canonicalizing `Example.COM.` -> `example.com`, expanding compressed IPv6 via `ipaddress.ip_address()`, applying Unicode `NFKC` normalization, and converting timestamps to `ISO 8601 UTC` eliminates false mismatches. Crucially, `osint-schema-check` ALWAYS keeps the raw `original_value` beside `normalized_value` so forensic audits can reverse-check normalization decisions.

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
