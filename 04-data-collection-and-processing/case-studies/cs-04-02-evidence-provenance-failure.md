# Case Study 04-02: Evidence Provenance Failure in an Investigation (Reconstructed Educational Scenario)

- **Case Study ID**: `cs-04-02`
- **Classification**: Reconstructed educational scenario (`harbor-ledger.example`)
- **Topics**: Destructive ETL overwrite, missing raw hashes, and Soft-404 API error blindness.

## 1. Background & Intelligence Requirements
An analyst scraped `harbor-ledger.example` into a single `results.csv` file, edited dates manually in a spreadsheet, and reported that 12 company compliance pages returned `"empty/missing"` on `2026-11-20`.

## 2. Scope, Data Sources & Methodology Flaws
1. **No Raw Preservation**: The script parsed HTML in memory and discarded raw HTTP headers and HTML bytes. When the site later updated its layout, nobody could verify whether the 12 pages were genuinely empty on `2026-11-20` or whether a CSS selector broke.
2. **Soft-404 / `429` Blindness**: Inspection of a test rerun showed the site returned `HTTP 200 OK` containing a JavaScript `"Rate limit exceeded — please wait"` banner on requests 15–26, which the script treated as "page had no compliance table."
3. **Spreadsheet Auto-Coercion**: Opening `results.csv` in a spreadsheet stripped leading zeros from `00419` registration IDs and converted `4-11` identifiers into `Apr 11` dates!

## 3. Corrected Provenance Architecture (`ELT`)
Applying `osint-pipeline` (`LAB-04-06`): save raw HTTP status + headers + body bytes first, hash immediately (`osint-manifest`), validate `Content-Type` and expected marker schemas before counting empty extractions, and load CSVs with explicit string types (`dtype=str`).

## 4. Alternative Explanations, Confidence & References
- **Alternative**: Could the 12 records actually have been deleted on `2026-11-20`? *Indeterminate without raw captures*—precisely illustrating why missing provenance collapses evidentiary confidence from High to Low/Unverifiable!
- **References**: NIST SP 800-86 (<https://csrc.nist.gov/pubs/sp/800/86/final>, accessed 2026-12-17); Berkeley Protocol (<https://www.ohchr.org/en/publications/policy-and-methodological-publications/berkeley-protocol-digital-open-source>, accessed 2026-12-17).
