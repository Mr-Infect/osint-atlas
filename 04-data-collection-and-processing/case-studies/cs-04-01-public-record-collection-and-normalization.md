# Case Study 04-01: Public-Record Data Collection and Normalization (Reconstructed Educational Scenario)

- **Case Study ID**: `cs-04-01`
- **Classification**: Reconstructed educational scenario (`civic-procurement.example`)
- **Topics**: Pagination errors, UTF-8 BOM, European date ambiguity, and conflict-aware CSV deduplication.

## 1. Background & Intelligence Requirements
A municipal transparency group collected 100,000 synthetic procurement award rows from a regional open-data portal (`civic-procurement.example`) to answer: *"Which vendors received duplicate contract awards across overlapping fiscal quarters?"*

## 2. Investigation Scope, Data Sources & Collection Methodology
Scope was restricted to publicly published CSV exports and the documented JSON cursor API (`LAB-04-03` & `LAB-04-05` patterns). Initial naive scripts used offset pagination (`?page=N`) and Pandas `read_csv().drop_duplicates()`, producing wrong vendor counts.

## 3. Evidence, Analysis & Technical Reasoning
Auditing the raw collection exposed four technical root causes:
1. **Offset Shift**: New rows inserted mid-scrape shifted offset pages, creating 142 artificial duplicate rows while skipping 19 records. Switching to cursor pagination (`next_cursor`) eliminated page drift.
2. **UTF-8 BOM (`\ufeff`) & Mojibake**: Windows CSV exports prefixed `\ufeffaward_id`, breaking naive header matches until opened with `encoding="utf-8-sig"`.
3. **Timestamp & Null Variance**: Dates mixed ISO UTC (`2026-11-04T00:00:00Z`), `DD/MM/YYYY`, and `"N/A"` strings; `osint-time` flagged ambiguous dates instead of guessing silently.
4. **Silent Contradiction Loss**: `drop_duplicates(keep="first")` hid 84 contract IDs where one row listed `status="Active"` and a later revision listed `status="Cancelled"`. Keeping conflict flags inside `osint-csv-clean` surfaced the exact disputed contracts.

## 4. Alternative Hypotheses, Findings & Confidence
- *Alternative*: Were contradictory status rows intentional fraud? *Refuted*: Timestamped API revisions showed normal post-award contract cancellations stored without superseding historical CSV rows.
- **Confidence**: High (verified deterministically across raw SHA-256 fixtures).
- **Limitations**: Synthetic reconstruction; real municipal portals may vary in rate limits and schema documentation.

## 5. Lessons Learned & References
1. Always preserve raw CSV/JSON responses before cleaning, use cursor pagination when offered, and log duplicate attribute conflicts rather than dropping rows silently.
2. **References**: RFC 4180 CSV, SQLite Docs (<https://www.sqlite.org/docs.html>, accessed 2026-12-17).
