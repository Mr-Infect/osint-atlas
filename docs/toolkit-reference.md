# Python Toolkit Reference

All utilities in `tools/osint_atlas/` are standard-library-first, type-checked (`mypy --strict`), linted (`ruff`), and covered by `pytest`.

| Command | Module | Purpose |
|---|---|---|
| `osint-atlas` | `cli.py` | Unified subcommand dispatcher |
| `osint-hash` | `evidence_hash.py` | Streaming SHA-256 / SHA-512 / BLAKE2b hashing and `--verify` |
| `osint-meta` | `file_metadata.py` | Passive magic-byte detection, extension mismatch warnings, PDF/PNG/ZIP inspection |
| `osint-manifest` | `manifest_gen.py` | Deterministic JSON chain-of-custody manifest creation and verification |
| `osint-validate` | `curriculum_validator.py` | Curriculum alignment, lab file completeness, and question bank schema check |
| `osint-exam` | `exam_engine.py` | Timed CLI practice engine with objective breakdown and JSON/CSV export |
| `osint-headers` | `http_analyzer.py` | HTTP request/response header attribution & cookie posture analyzer |
| `osint-exposure-server` | `exposure_server.py` | Strictly `127.0.0.1` loopback browser exposure & tracking inspection server |
| `osint-redact` | `metadata_redactor.py` | Safe non-destructive PNG/JPEG EXIF/XMP/tEXt metadata stripper |
| `osint-opsec` | `opsec_checklist.py` | Threat-modeled pre-investigation OPSEC checklist generator |
| `osint-dnslog` | `dns_log_analyzer.py` | Sanitized DNS query log analyzer for Do53 leaks & high-entropy canaries |
| `osint-query` | `search_query_builder.py` | Engine-aware Boolean search query builder with deprecation warnings |
| `osint-url` | `url_normalizer.py` | RFC 3986 URL canonicalizer, Google redirect unwrapper, & UTM stripper |
| `osint-rss` | `rss_collector.py` | RSS 2.0 & Atom feed collector, normalizer, and URL/hash deduplicator |
| `osint-archive` | `archive_parser.py` | Wayback CDX, Common Crawl CDXJ, and ISO 28500 WARC metadata parser |
| `osint-search-compare` | `search_comparator.py` | Multi-engine SERP overlap (Jaccard) and unique discovery analyzer |
| `osint-cite` | `source_citation.py` | Provenance citation ledger & circular-reporting cluster detector |
