# ATLAS Intelligence Workbench & Local API

The **ATLAS Intelligence Workbench** (`osint-workbench`) unifies OSINT-ATLAS ingestion, content-addressed SHA-256 storage, SQLite FTS5 BM25 search, ACH matrices, entity merge audits, timelines, deterministic reporting, and Phase 7 retrieval contracts inside a lightweight localhost interface (`127.0.0.1`).

## Launch Locally (`4–8 GB RAM Friendly`)

```bash
.venv/bin/osint-workbench --seed-demo --host 127.0.0.1 --port 8765
```

- Open `http://127.0.0.1:8765/` for the responsive HTML 12-view workspace (Jinja2 `autoescape=True`).
- Inspect machine-readable OpenAPI `3.1` spec at `http://127.0.0.1:8765/openapi.json`.
- Non-loopback binding automatically rejects startup unless explicit `--auth-token` Bearer authentication is provided.

## 12 Integrated Workbench Views
1. **Cases Overview** (`/?view=overview`)
2. **PIRs & Scope** (`/?view=requirements`)
3. **Evidence Explorer + FTS5 Search** (`/?view=evidence`)
4. **Source Registry & Admiralty Ratings** (`/?view=sources`)
5. **Entity Explorer & Merge Status** (`/?view=entities`)
6. **Relationship Graph Edges** (`/?view=graph`)
7. **Event Timeline (UTC)** (`/?view=timeline`)
8. **Indicator Table (Defanged)** (`/?view=indicators`)
9. **ACH Matrix Hypotheses** (`/?view=ach`)
10. **Analytical Findings & Approvals** (`/?view=findings`)
11. **Report Builder** (`/?view=report`)
12. **Immutable Audit History** (`/?view=audit`)
""",
    Overwrite:true,Path: