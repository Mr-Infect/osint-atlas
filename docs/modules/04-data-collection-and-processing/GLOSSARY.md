# Module 04: Glossary

- **Columnar Storage (DuckDB / Parquet)**: Storing table values by column rather than row, accelerating analytical aggregations and `GROUP BY` scans on large datasets.
- **Content Negotiation**: HTTP mechanism (`Accept`, `Accept-Encoding`, `Accept-Language`) allowing client and server to select representation format and compression.
- **Cursor Pagination**: Stateless/keyset API pagination passing an opaque `next_cursor` or last-seen ID so concurrent insertions do not cause duplicate or skipped records.
- **DOM (Document Object Model)**: Browser/parser tree representation of HTML elements queryable via CSS selectors or XPath.
- **ELT vs. ETL**: Extract-Load-Transform (preserve immutable raw payloads first, transform into clean tables downstream—preferred for OSINT provenance) vs. Extract-Transform-Load.
- **Exponential Backoff**: Doubling retry wait intervals (`base * 2^attempt + jitter`) after `429` or `503` transient failures while honoring `Retry-After`.
- **JSON Lines (`.jsonl` / NDJSON)**: Newline-delimited stream where each line is an independent JSON object, enabling low-RAM streaming ingestion.
- **Data Lineage**: Auditable trace recording every transformation step from raw source hash through normalized analytic output.
