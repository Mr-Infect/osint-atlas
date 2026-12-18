# Tool Guide: `Pandas`

- **Tool Name**: Pandas
- **Purpose**: Python tabular DataFrame library for cleaning, merging, normalizing dates, reshaping, and summarizing structured CSV/JSON datasets.
- **Official Documentation**: <https://pandas.pydata.org/docs/>
- **License**: BSD 3-Clause
- **Installation (`Environment modification`)**: `pip install pandas` inside `.venv`.
- **Low-RAM Best Practices (4–8 GB Systems)**:
  - Specify explicit `dtype={"id": "string"}` so leading zeros (`00412`) aren't coerced to integers!
  - Pass `chunksize=10000` to `pd.read_csv()` when triaging 100k–1M+ rows, or offload aggregations to **DuckDB** / **SQLite**.
  - Never call `.drop_duplicates()` blindly without auditing conflicting attribute columns first.
- **Alternatives**: DuckDB, SQLite, Python `csv` + `osint-csv-clean`, Polars.
- **Associated Labs**: `LAB-04-05` (`GOSI-OBJ-03`, `SEC497-S5-03`).
- **Last Verified Date**: `2026-12-17`
