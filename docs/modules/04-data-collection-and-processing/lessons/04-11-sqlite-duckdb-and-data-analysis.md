# Lesson 04-11: SQLite, DuckDB, and Data Analysis

- **Lesson ID**: `04-11`
- **Estimated Study Duration**: 135 minutes
- **Prerequisites**: [`04-10`](04-10-data-normalization-and-deduplication.md)

## 1. Scaling to 100,000+ Records on a 4–8 GB RAM Laptop

Opening a 150 MB CSV with 200,000 rows in a GUI spreadsheet crashes or freezes modest hardware. Loading unstructured JSON arrays into Pandas carelessly consumes 5–10× raw file RAM. Pairing **streaming Python ingestion** with **SQLite** (row-oriented relational storage) and **DuckDB** (columnar analytical SQL directly over CSV/JSONL/Parquet) lets investigators analyze millions of rows cleanly in under 500 MB RAM.

## 2. Internal Working Principles: SQLite vs. DuckDB vs. Pandas

| Engine | Storage Layout | Ideal OSINT Workload | Memory Profile |
|---|---|---|---|
| **SQLite** | Single-file B-tree **row store**; `PRIMARY KEY`, `FOREIGN KEY`, `CREATE INDEX` | Relational entity databases, case notebooks, fast point lookups (`WHERE domain = ?`) | Very low (`~10–50 MB`) |
| **DuckDB** | Vectorized in-process **columnar OLAP engine** | Fast `GROUP BY`, window functions, joins directly across raw 100k–10M row CSV/Parquet/JSONL files | Streaming out-of-core execution |
| **Pandas** | In-memory NumPy/Arrow DataFrames | Medium tabular cleaning (`< 500k` rows), quick pivots, plotting | High (`3–8×` raw CSV size in RAM unless `chunksize` used) |

```mermaid
flowchart LR
    CSV["100,000+ Raw Messy Records (CSV / JSONL)"] -->|"Streaming Normalize & Clean (chunked)"| CLEAN["Normalized Records + Conflict Log"]
    CLEAN -->|"Row Lookups / Case DB"| SQL["SQLite (Indexed Tables + Foreign Keys)"]
    CLEAN -->|"Fast Aggregations / Joins"| DUCK["DuckDB (Columnar SQL / Parquet)"]
    SQL --> Q["Parameterized SQL Queries -> Evidence Summary"]
    DUCK --> Q
```
*Caption: Memory-Efficient Bulk OSINT Data Architecture for 4–8 GB Hardware (original diagram).*

### Relational Integrity & Safe SQL
- Always define `PRIMARY KEY`s and `CREATE INDEX idx_name ON table(col)` before joining large SQLite tables; unindexed joins degrade from milliseconds to minutes ($O(N \times M)$).
- **Never** build SQL queries with Python f-strings (`f"WHERE name = '{user_input}'"`)—scraped strings containing quotes cause syntax crashes or SQL injection! Always use parameterized queries (`cursor.execute("... WHERE name = ?", (val,))`).

## 3. Practical Laboratory & Knowledge Checks

Complete [`LAB-04-05`: Large Dataset Investigation (100,000+ Records)](../labs/lab-04-05-large-dataset-investigation/README.md) to generate 100,000 synthetic records containing duplicates, missing values, invalid timestamps, mojibake encoding errors, and contradictory rows, then clean and query them inside SQLite (and optionally DuckDB/Pandas) cleanly within modest RAM.

- **GOSI Alignment**: `GOSI-OBJ-03`, `SEC497-S5-03`.
- **Questions**:
  1. Why does DuckDB outperform SQLite on full-table `GROUP BY` aggregations across millions of rows, while SQLite excels at indexed single-record lookups?
  2. Why should Pandas `read_csv(..., chunksize=10000)` or DuckDB/SQLite streaming be used on 4 GB RAM machines?
- **References**:
  1. SQLite Documentation (<https://www.sqlite.org/docs.html>, accessed 2026-12-17; Public Domain).
  2. DuckDB Documentation (<https://duckdb.org/docs/>, accessed 2026-12-17; MIT).
  3. Pandas User Guide (<https://pandas.pydata.org/docs/>, accessed 2026-12-17; BSD 3-Clause).

**Next Lesson**: [`04-12`: Document Metadata and Evidence Acquisition](04-12-document-metadata-and-evidence-acquisition.md)
