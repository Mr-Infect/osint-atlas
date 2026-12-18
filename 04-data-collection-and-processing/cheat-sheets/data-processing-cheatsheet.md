# Cheat Sheet: HTTP, Data Formats & Bulk Processing

## 1. HTTP Status Action Matrix
- `200` / `206`: Validate `Content-Type` (watch out for Soft-404 HTML!) → Save Raw + Hash.
- `301` / `302` / `307` / `308`: Inspect `Location:` before following across domains.
- `401` / `403` / `404`: **Stop retrying**; check auth header, scope, or URL validity.
- `429` / `503`: **Honor `Retry-After`**, apply exponential backoff + jitter.

## 2. Format Pitfalls
- **Excel/Windows CSV**: Open with `encoding="utf-8-sig"`, `dtype=str` (keep leading zeros!), watch for `=cmd` formula cells.
- **YAML**: Always `yaml.safe_load()` (never `yaml.load()`).
- **Timestamps**: Normalize to UTC ISO 8601 (`YYYY-MM-DDTHH:MM:SSZ`) via `osint-time`.
- **100k+ Rows on 4 GB RAM**: Stream CSV/JSONL → SQLite (indexed) or DuckDB (`read_csv_auto`).
