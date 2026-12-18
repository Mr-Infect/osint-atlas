# Glossary — Module 13

- **BM25**: Probabilistic ranking function used natively by SQLite FTS5 accounting for term saturation and document length normalization.
- **Content-Addressed Storage (`CAS`)**: Storage layout where each blob's path is derived deterministically from its cryptographic digest (`objects/aa/bb/<sha256>`), yielding automatic byte deduplication and tamper detectability.
- **Idempotency**: Running a pipeline or migration N times yields identical database state without duplicating records (`INSERT OR REPLACE` / migrations table).
- **Parameterized SQL**: Passing query values via `?` placeholders rather than f-string interpolation, preventing SQL injection structurally.
- **Path Traversal Prevention**: Resolving paths with `Path.resolve()` and enforcing `root in candidate.parents` before file I/O.
- **XXE (XML External Entity)**: XML parser vulnerability mitigated cleanly by `xml.etree.ElementTree` in stdlib (never resolve external DTD entities).
