# Tool Guide: `Pandas` (Multi-Jurisdiction Procurement & Financials)

*Extends [Module 04 Pandas Guide](../../04-data-collection-and-processing/tools/pandas.md).*

- **Official Documentation**: [Pandas User Guide](https://pandas.pydata.org/docs/) | **License**: BSD-3-Clause | **Verified**: `2026-12-17`
- **Interaction Tier**: `Local processing` (optional; `.venv` labs provide pure-Python stdlib alternatives `osint-fin` & `osint-corp-norm`).

## Usage Notes
Use `pandas.read_csv(..., dtype={"cik": str, "company_number": str})` so leading zeros inside corporate IDs (`"0000320193"`, `"01234567"`) are NEVER truncated into floats (`320193.0`) during ingestion!
