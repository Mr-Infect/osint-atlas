# Chapter 13-09: Deterministic Text Extraction & Validation

- **Alignment**: `GOSI-OBJ-03` (`SEC497-S5-03` automation triage foundations + Supplementary Engineering Specialization)
- **Execution Mode**: `Local processing` (`<= 8 GB RAM`, stdlib + SQLite + `.venv`)

![Architecture](../assets/inverted-fts5-search.svg)

## Engineering Walkthrough & Architecture

Deterministic regex + validation pipelines (`dw_ioc_extractor`, `corpus_search`) normalize Unicode, validate IPv4/IPv6 syntax cleanly with `ipaddress`, cross-check warninglists (`8.8.8.8`, `cdn-edge.test`), tag extraction provenance (`method + evidence_ref`), and block inference of private sensitive attributes.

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
