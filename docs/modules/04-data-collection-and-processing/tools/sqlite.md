# Tool Guide: `SQLite`

- **Tool Name**: SQLite (`sqlite3` CLI & Python stdlib `sqlite3`)
- **Purpose**: Zero-configuration, serverless relational SQL database stored in a single cross-platform file—bundled directly inside Python's standard library.
- **Official Documentation**: <https://www.sqlite.org/docs.html>
- **License**: Public Domain
- **Architecture & Internal Working Principles**: B-tree row store supporting ACID transactions, `PRIMARY KEY` constraints, `FOREIGN KEY` lineage links, and B-tree indexes (`CREATE INDEX`).
- **Practical Commands (`Local processing` | `Read-only` query)**:
  ```bash
  sqlite3 -header -column lab.sqlite "SELECT status, COUNT(*) FROM records GROUP BY status;"
  ```
- **Security & Performance**: Always parameterize queries (`?` placeholders) in Python; create indexes on join/filter keys (`entity_id`, `domain`) before joining 100k+ rows.
- **Limitations & When NOT to Use**: Slower than columnar DuckDB for wide multi-million-row full-table scans; not built for concurrent multi-host writes.
- **Associated Labs**: `LAB-04-05`, `LAB-04-06` (`GOSI-OBJ-03`, `SEC497-S5-03`).
- **Last Verified Date**: `2026-12-17`
