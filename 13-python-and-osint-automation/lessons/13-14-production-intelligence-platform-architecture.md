# Chapter 13-14: Production Platform Architecture & Low-Resource Scaling

- **Alignment**: `GOSI-OBJ-03` (`SEC497-S5-03` automation triage foundations + Supplementary Engineering Specialization)
- **Execution Mode**: `Local processing` (`<= 8 GB RAM`, stdlib + SQLite + `.venv`)

![Architecture](../assets/python-package-architecture.svg)

## Engineering Walkthrough & Architecture

Good engineering keeps baseline execution effortless on 4–8 GB RAM laptops (SQLite FTS5, stdlib HTTP/CAS, pure-Python TF-IDF/Graph algorithms) while exposing clean `Protocol` interfaces (`phase7_contracts.py`) so optional advanced environments can swap PostgreSQL, OpenSearch, FastAPI, or vetted Phase 7 AI adapters cleanly without rewriting domain logic.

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
