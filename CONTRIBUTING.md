# Contributing to OSINT-ATLAS

Thank you for helping keep professional OSINT education free and rigorous.

OSINT-ATLAS is concluded at **Phase 8** (maintenance mode). Pull requests focus cleanly on bug fixes, security patches, documentation clarity, and automated test stability rather than adding new modules or roadmap phases.

## Contribution Rules
1. **Originality**: All prose, diagrams, labs, datasets, and questions must be original or explicitly compatible with CC BY-SA 4.0 (content) / MIT (code). Never submit proprietary course content or recalled certification questions.
2. **Verification**: Cite authoritative sources with access dates in `references/` and `SOURCES.md`. Test all commands and code locally before submitting.
3. **Safety**: Follow `ETHICS.md`. Use fictional entities, synthetic PII, RFC 2606 domains, and RFC 5737 IP blocks.
4. **Quality Checks**: Run `.venv/bin/ruff check .`, `.venv/bin/mypy tools`, `.venv/bin/pytest`, and `.venv/bin/mkdocs build --strict` before opening a PR.

## Technical & Educational Review Checklist
- Does the lesson follow the progressive 4-level explanation model?
- Are command examples labeled (`Read-only`, `Local processing`, `External network request`, `Environment modification`)?
- Does every lab include offline fixtures, verification, and cleanup instructions?
- Run `.venv/bin/osint-validate --repo-root .` cleanly against updated `curriculum-map.json`?
