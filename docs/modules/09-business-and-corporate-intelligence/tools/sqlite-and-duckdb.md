# Tool Guide: `SQLite` & `DuckDB` (Procurement & Registry Joins)

*Extends Module 04 [SQLite](../../04-data-collection-and-processing/tools/sqlite.md) and [DuckDB](../../04-data-collection-and-processing/tools/duckdb.md) guides.*

- **Official Documentation**: [SQLite](https://sqlite.org/docs.html) (Public Domain) & [DuckDB](https://duckdb.org/docs/) (MIT) | **Verified**: `2026-12-17`
- **Interaction Tier**: `Local processing`.

## Corporate Intelligence Query Pattern
Join multi-million-row open procurement CSVs against corporate registry snapshots via SQLite/DuckDB indexing (`CREATE INDEX idx_norm_name ON entities(normalized_name)`) safely inside 4 GB RAM without loading full tables into memory (`04-11`, `09-09`).
