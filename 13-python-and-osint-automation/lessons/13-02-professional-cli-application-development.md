# Chapter 13-02: Composable Intelligence CLI Architecture

- **Alignment**: `GOSI-OBJ-03` (`SEC497-S5-03` automation triage foundations + Supplementary Engineering Specialization)
- **Execution Mode**: `Local processing` (`<= 8 GB RAM`, stdlib + SQLite + `.venv`)

![Architecture](../assets/python-package-architecture.svg)

## Engineering Walkthrough & Architecture

Well-designed OSINT CLIs (`argparse`, `click`, optional `typer`/`rich`) treat `stdout` strictly as data (JSON/CSV lines cleanly pipeable into `jq`), send diagnostics to `stderr`, support explicit exit codes (`0` OK, `1` runtime failure, `2` usage syntax), and preserve idempotent `-o/--output` paths.

In `osint-atlas`, a unified dispatcher ([cli.py](../../tools/osint_atlas/cli.py)) delegates cleanly across 45+ focused modules (`osint-db`, `osint-cas`, `osint-ach`) without circular imports.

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
