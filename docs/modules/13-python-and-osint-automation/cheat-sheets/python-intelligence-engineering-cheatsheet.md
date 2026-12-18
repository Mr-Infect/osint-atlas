# Module 13 Engineering & AppSec Cheat Sheet

## Core Platform CLIs (`Local processing`)
```bash
.venv/bin/osint-schema-check records.json
.venv/bin/osint-cas --store lab-work/cas ingest sample.json
.venv/bin/osint-db --db lab-work/intel.sqlite migrate
.venv/bin/osint-db --db lab-work/intel.sqlite stats
.venv/bin/osint-corpus "c2-mirror.test" --db lab-work/intel.sqlite
.venv/bin/osint-run-pipeline fixture.json --case-id CASE-01
```

## Non-Negotiable AppSec Rules
1. **Zero `pickle.loads()`** on imported files.
2. **Zero `shell=True`** in subprocess calls.
3. **Parameterized `?` SQL strictly** (`SELECT * FROM t WHERE id = ?`).
4. **Escape rendered HTML** (`html.escape()` or Jinja2 `autoescape=True`).
5. **Guard archives & file joins** (`safe_resolve_child`, reject `..` / symlinks).
