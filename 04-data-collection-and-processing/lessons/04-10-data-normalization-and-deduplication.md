# Lesson 04-10: Data Normalization and Deduplication

- **Lesson ID**: `04-10`
- **Estimated Study Duration**: 120 minutes
- **Prerequisites**: [`04-09`](04-09-regular-expressions-and-text-processing.md)

## 1. Why Normalization Must Precede Counting or Joining

Real public-record dumps arrive messy: `"2026-12-01"`, `"01/12/2026"`, `"Dec 1, 2026 09:00 EST"`, and Unix epoch `1796115600` inside the same column; `"Northwind Corp."`, `"  northwind   corp  "`, and `"Northwind\u00a0Corp"` (non-breaking space); missing nulls (`""`, `"N/A"`, `"null"`, `"-"`); and duplicated rows across paginated snapshots. Without deterministic **normalization** and **deduplication**, counts, timelines, and SQL joins produce wrong intelligence.

## 2. Internal Working Principles

1. **Unicode & Whitespace Canonicalization**: Apply `unicodedata.normalize("NFC", text)`, replace non-breaking spaces/newlines, collapse repeated internal spaces, and normalize case for matching keys while keeping display strings intact.
2. **Timestamp Normalization (`osint-time`)**: Parse heterogeneous formats explicitly (rejecting ambiguous `01/02/2026` unless locale order is declared!) and convert every timestamp into **ISO 8601 UTC (`YYYY-MM-DDTHH:MM:SSZ`)**.
3. **Null Standardization**: Map `""`, `"NA"`, `"N/A"`, `"None"`, `"-"` consistently to `None` / SQL `NULL`.
4. **Exact vs. Fuzzy Deduplication**:
   - *Exact*: Deduplicate by normalized canonical key (`(normalized_domain, normalized_id)` or SHA-256 of canonical row) while retaining **earliest/latest observed timestamps** or **conflicting attribute flags** rather than silently discarding contradictory rows!
   - *Fuzzy*: Token/edit similarity (covered deeply in Module 05) flags near-duplicates (`"Northstar Group LLC"` vs. `"Northstar Group Ltd"`) for human or rule-based review.

## 3. Practical Commands (`Local processing`)

Use OSINT-ATLAS's `osint-time` (`tools/osint_atlas/timestamp_utils.py`) and `osint-csv-clean` (`tools/osint_atlas/csv_cleaner.py`):

```bash
# Label: Local processing | Read-only
.venv/bin/osint-time "Tue, 01 Dec 2026 09:00:00 -0500"

# Label: Local processing | Environment modification (writes clean CSV & audit summary)
.venv/bin/osint-csv-clean messy-records.csv --dedup-key entity_id --output clean-records.csv --json
```

## 4. Common Mistakes, Knowledge Check & References

- **Mistake**: Silently dropping duplicate IDs with `.drop_duplicates(keep="first")` when the two duplicate rows carry **contradictory status values** (`Active` vs. `Dissolved`)! Always log conflicts before deduplicating.
- **GOSI Alignment**: `GOSI-OBJ-03`, `SEC497-S5-03`.
- **Questions**:
  1. Why is converting timestamps into UTC ISO 8601 mandatory before merging multi-source timelines?
  2. What critical analytical risk occurs when `.drop_duplicates()` silently discards conflicting rows?
- **References**:
  1. Python `unicodedata` & `datetime` Docs (<https://docs.python.org/3/library/>, accessed 2026-12-17).

**Next Lesson**: [`04-11`: SQLite, DuckDB, and Data Analysis](04-11-sqlite-duckdb-and-data-analysis.md)
