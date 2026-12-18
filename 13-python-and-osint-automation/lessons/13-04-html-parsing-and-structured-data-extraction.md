# Chapter 13-04: Safe HTML, DOM, XML & RSS Extraction

- **Alignment**: `GOSI-OBJ-03` (`SEC497-S5-03` automation triage foundations + Supplementary Engineering Specialization)
- **Execution Mode**: `Local processing` (`<= 8 GB RAM`, stdlib + SQLite + `.venv`)

![Architecture](../assets/http-api-architecture.svg)

## Engineering Walkthrough & Architecture

Static HTML, RSS/Atom XML, and JSON-LD script blocks carry structured intelligence cleanly when parsed deterministically (`html.parser`, `xml.etree.ElementTree`, optional `BeautifulSoup`/`lxml`/`Playwright` inside controlled sandboxes). Always parse imported HTML/XML strictly as inert untrusted data—disabling external DTD entity expansion (`defusedxml` / Python stdlib non-DTD defaults) and handling mixed encodings safely.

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
