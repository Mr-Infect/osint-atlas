# Chapter 13-01: Python Engineering Foundations for OSINT

- **Alignment**: `GOSI-OBJ-03` (`SEC497-S5-03` automation triage foundations + Supplementary Engineering Specialization)
- **Execution Mode**: `Local processing` (`<= 8 GB RAM`, stdlib + SQLite + `.venv`)

![Architecture](../assets/python-package-architecture.svg)

## Engineering Walkthrough & Architecture

Transitioning from fragile scratch scripts to reliable investigative engineering hinges on virtual isolation (`.venv`), strict type contracts (`dataclass(frozen=True)`, `typing.Protocol`), deterministic resource cleanup (`with` context managers), `pathlib.Path`, and structured JSON logging.

Line-by-line discipline: isolate configuration cleanly from logic, fail loudly with typed exceptions (`ValueError`, `FileNotFoundError`) instead of bare `except:`, and pair every helper with deterministic unit tests in `pytest`.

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
