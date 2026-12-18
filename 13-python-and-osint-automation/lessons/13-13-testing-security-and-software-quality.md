# Chapter 13-13: Software Security, Defensive AppSec & Testing

- **Alignment**: `GOSI-OBJ-03` (`SEC497-S5-03` automation triage foundations + Supplementary Engineering Specialization)
- **Execution Mode**: `Local processing` (`<= 8 GB RAM`, stdlib + SQLite + `.venv`)

![Architecture](../assets/evidence-cas-custody.svg)

## Engineering Walkthrough & Architecture

Treating external OSINT evidence as hostile requires: zero `pickle.loads`, zero `shell=True`, parameterized SQL (`?`), `html.escape` / Jinja2 `autoescape=True`, strict path-traversal containment (`safe_resolve_child`), symlink/zip-slip tar guards (`safe_extract_tar`), and security regression tests enforced automatically alongside `ruff`, `mypy`, and `pytest`.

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
