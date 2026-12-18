# Tool Guide: `DuckDB`

- **Tool Name**: DuckDB
- **Purpose**: High-speed in-process **columnar OLAP SQL** engine capable of querying 100k–10M+ row CSV, JSONL, and Parquet files directly without pre-loading into RAM.
- **Official Documentation**: <https://duckdb.org/docs/>
- **License**: MIT
- **Installation (`Environment modification`)**: `pip install duckdb` inside `.venv` (or single-binary CLI).
- **Internal Working Principles**: Vectorized columnar execution processes column slices in CPU cache with out-of-core spilling—dramatically faster and lighter on RAM than Pandas for `GROUP BY`, `JOIN`, and deduplication scans.
- **Example Query (`Local processing` | `Read-only`)**:
  ```sql
  SELECT status, COUNT(*) AS cnt
  FROM read_csv_auto('bulk-100k.csv', ignore_errors=true)
  GROUP BY status ORDER BY cnt DESC;
  ```
- **Limitations & When NOT to Use**: Designed for analytical batch scans rather than high-concurrency OLTP row updates (`SQLite` is built into Python stdlib with zero installs for lightweight cases).
- **Associated Labs**: `LAB-04-05` (`GOSI-OBJ-03`, `SEC497-S5-03`).
- **Last Verified Date**: `2026-12-17`
