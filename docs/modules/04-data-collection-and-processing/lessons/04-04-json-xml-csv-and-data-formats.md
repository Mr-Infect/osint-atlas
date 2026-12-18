# Lesson 04-04: JSON, XML, CSV, and Data Formats

- **Lesson ID**: `04-04`
- **Estimated Study Duration**: 120 minutes
- **Prerequisites**: [`04-03`](04-03-html-dom-and-structured-web-data.md)

## 1. Why Data Format Mastery Prevents Silent Corruption

OSINT pipelines ingest five primary structured text formats: **JSON**, **JSON Lines (`.jsonl`)**, **XML**, **CSV**, and **YAML**. Misunderstanding escaping, nested types, character encodings (UTF-8 vs. Latin-1/Windows-1252), or schema drift causes silent truncation, shifted CSV columns, or broken joins across datasets.

## 2. Internal Working Principles of Each Format

| Format | Structure & Strengths | Common OSINT Pitfalls |
|---|---|---|
| **JSON (`RFC 8259`)** | Objects `{}`, arrays `[]`, typed numbers/booleans/`null`, strictly UTF-8 | Must load entire top-level array into RAM unless converted to JSONL; trailing commas invalid |
| **JSON Lines (`.jsonl` / NDJSON)** | One independent JSON object per `\n` line | Ideal for **streaming 100k+ records** on 4 GB RAM laptops (`jq -c`, line-by-line Python) |
| **XML** | Tag hierarchy, attributes, namespaces (`xmlns="http://..."`), XPath queryable | XML entity expansion ("Billion Laughs" XXE/DoS)—never parse untrusted XML with unsafe C parsers allowing external entities! |
| **CSV (`RFC 4180`)** | Delimited tabular text with `"` quoting | Unescaped commas/newlines inside fields, semicolon `;` European exports, Excel stripping leading zeros (`00412` → `412`), CSV formula injection (`=CMD|...`) |
| **YAML** | Human-readable indentation-based config/metadata | **Norway problem** (`NO` unquoted parsed as boolean `False` in YAML 1.1!); **always** use `yaml.safe_load()`, never `yaml.load()` (arbitrary Python object execution!) |

### Unicode, UTF-8 & Character Encoding Errors
- **UTF-8** encodes all Unicode codepoints in 1–4 bytes backward-compatible with ASCII.
- **Mojibake** (`MÃ¼nchen` instead of `München`) happens when UTF-8 bytes are decoded as `Latin-1`/`CP1252` and re-encoded as UTF-8.
- **UTF-8 BOM (`\xef\xbb\xbf`)**: Windows/Excel CSV exports frequently prepend a Byte Order Mark, breaking naive `row["id"]` header lookups (`"\ufeffid"`!) unless opened with Python `encoding="utf-8-sig"`.

## 3. Practical Commands: Flattening JSON & Cleaning CSV (`Local processing`)

```bash
# Label: Local processing | Read-only
# Query nested JSON arrays cleanly with jq
jq -r '.entities[] | [.id, .name, .jurisdiction] | @csv' 04-data-collection-and-processing/labs/lab-04-02-structured-data-extraction/fixtures/entities.json

# Label: Local processing | Environment modification (writes normalized output)
# Flatten nested JSON into dot-separated tabular rows using osint-json-norm
.venv/bin/osint-json-norm 04-data-collection-and-processing/labs/lab-04-02-structured-data-extraction/fixtures/entities.json --record-path entities --format csv -o lab-work/entities-flat.csv
```

## 4. Common Mistakes, Security Warnings & Knowledge Check

- **Security Warning (CSV Formula Injection)**: Never open untrusted scraped CSVs directly in Excel/LibreOffice without checking for leading `=`, `+`, `-`, `@` cell formulas!
- **Security Warning (YAML / XML)**: Always use `yaml.safe_load` and hardened XML parsers (`defusedxml` / standard `ElementTree` with no external entity resolution).
- **Practical Lab**: Complete [`LAB-04-02`](../labs/lab-04-02-structured-data-extraction/README.md).
- **GOSI Alignment**: `GOSI-OBJ-03`.
- **Questions**:
  1. Why should Python read exported Windows/Excel CSVs using `encoding="utf-8-sig"`?
  2. Why is JSON Lines (`.jsonl`) preferred over a single multi-hundred-megabyte JSON array on a 4 GB RAM machine?
- **References**:
  1. RFC 8259 (JSON) (<https://www.rfc-editor.org/rfc/rfc8259>, accessed 2026-12-17).
  2. jq Manual (<https://jqlang.github.io/jq/manual/>, accessed 2026-12-17).

**Next Lesson**: [`04-05`: REST APIs and Authentication](04-05-rest-apis-and-authentication.md)
