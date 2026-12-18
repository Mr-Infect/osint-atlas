# Python Toolkit Reference

All utilities in `tools/osint_atlas/` (`130` source files, **`86` registered CLI commands** in `pyproject.toml`) are strictly type-checked (`mypy --strict`), linted (`ruff`), and covered by `pytest`.

## Core Tool Groups

- **Core Evidence, Curriculum & Exam (`osint-*`)**: `osint-atlas`, `osint-hash`, `osint-meta`, `osint-manifest`, `osint-validate`, `osint-exam` (`--gosi-only`), `osint-docs-sync`.
- **OPSEC, Search & Collection (Modules 02–04)**: `osint-headers`, `osint-exposure-server`, `osint-redact`, `osint-opsec`, `osint-dnslog`, `osint-query`, `osint-url`, `osint-rss`, `osint-archive`, `osint-search-compare`, `osint-cite`, `osint-collect`, `osint-json-norm`, `osint-csv-clean`, `osint-time`, `osint-extract`, `osint-pipeline`.
- **Identity, Social, GEOINT & Infra (Modules 05–08)**: `osint-id-gen`, `osint-resolve`, `osint-eval-linkage`, `osint-soc-gen`, `osint-graph`, `osint-temporal`, `osint-narrative`, `osint-img-meta`, `osint-phash`, `osint-img-dup`, `osint-video`, `osint-ocr`, `osint-coord`, `osint-geojson`, `osint-raster`, `osint-dns`, `osint-rdap`, `osint-x509`, `osint-ct`, `osint-eml`, `osint-asn`, `osint-infra-graph`, `osint-infra-time`.
- **Corporate, Dark Web & Wireless (Modules 09–11)**: `osint-corp-norm`, `osint-corp-graph`, `osint-fin`, `osint-corp-dd`, `osint-dw-gen`, `osint-dw-collect`, `osint-dw-forum`, `osint-dw-ioc`, `osint-dw-dedup`, `osint-dw-actors`, `osint-dw-stix`, `osint-dw-advisory`, `osint-dw-chain`, `osint-dw-monitor`, `osint-rf-gen`, `osint-iq`, `osint-fft`, `osint-wifi`.
- **Analysis, CAS, Database, Workbench & Reporting (Modules 12–14)**: `osint-source-eval`, `osint-ach`, `osint-bayes`, `osint-intel-graph`, `osint-timeline`, `osint-schema-check`, `osint-cas`, `osint-db`, `osint-corpus`, `osint-run-pipeline`, `osint-report-gen`, `osint-workbench`.
- **AI Engineering & Specializations (Phases 7–8)**: `osint-ai-foundations`, `osint-ai-rag`, `osint-ai-graphrag`, `osint-ai-extract`, `osint-ai-mcp`, `osint-ai-agents`, `osint-ai-bench`, `osint-skill-passport`, `osint-darkint-gen`.
