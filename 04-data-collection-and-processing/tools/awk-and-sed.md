# Tool Guide: `awk` & `sed`

- **Tools**: GNU/POSIX `awk` and `sed`
- **Purpose**: Streaming text field extraction (`awk`) and line/pattern stream editing (`sed`) on large CSV/TSV/log dumps with near-zero RAM usage.
- **Official Docs**: GNU `gawk` (<https://www.gnu.org/software/gawk/manual/>) & GNU `sed` (<https://www.gnu.org/software/sed/manual/>) — GNU GPL v3+.
- **Examples (`Local processing` | `Read-only`)**:
  ```bash
  # Preview lines 1-15 of a 100,000-row CSV safely without loading it into memory
  sed -n '1,15p' bulk-100k.csv
  # Count records per status in column 3 using awk associative array
  awk -F',' 'NR>1 {cnt[tolower($3)]++} END {for (k in cnt) print k, cnt[k]}' bulk-100k.csv
  ```
- **Limitations & When NOT to Use**: Standard `awk -F','` splits naively on commas inside quoted CSV strings (`"Northwind, Inc."`)! Use Python `csv`, `osint-csv-clean`, SQLite, or DuckDB whenever fields contain embedded commas or newlines.
- **Associated Labs**: `LAB-04-02`, `LAB-04-05` (`GOSI-OBJ-03`).
- **Last Verified Date**: `2026-12-17`
