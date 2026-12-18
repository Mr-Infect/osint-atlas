# Lesson 03-06: Document and Public Record Discovery

- **Lesson ID**: `03-06`
- **Estimated Study Duration**: 120 minutes
- **Prerequisites**: [`03-05`](03-05-search-engine-comparison.md)

## 1. Why Documents & Public Records Outperform Web Marketing Copy

Corporate homepages are curated marketing brochures. By contrast, **publicly indexed documents** (PDFs, CSVs, XLSX spreadsheets, DOCX filings) and **government open-data portals** (procurement tenders, court dockets, environmental permits, SEC/EDGAR/Companies House registries, patent databases) frequently contain unedited primary facts: exact legal entity names, contract values, board signatures, and timestamps.

## 2. Internal Working Principles: How Engines Index Non-HTML Documents

Search crawlers extract text streams from binary and XML formats (`PDF`, `DOCX`, `XLSX`, `PPTX`, `CSV`) into the same inverted index used for HTML, attaching an inferred `filetype` / `ext` token:
- **HTML `<title>` vs. PDF `/Title`**: `intitle:` against a PDF often matches the PDF `/Info` `/Title` metadata field (e.g., `"Board Resolution 2025"` or a forgotten draft filename `"Microsoft Word - draft_v3.docx"`!) rather than the bold heading on Page 1.
- **Unindexed Scanned PDFs**: If a municipal scan is a JPEG wrapped inside a PDF without an embedded OCR text layer, `filetype:pdf "Northwind"` will **not** match it—you must discover the document via URL/title or host portal navigation and run local OCR (Module 07).

## 3. Authoritative Public Record Channels (Direct Querying Beats Web Search)

Search engines index only a thin surface slice of government databases because most registry records sit behind search forms (**Deep Web**):
1. **Use Search Engines to Locate the Portal**: `site:.gov "procurement" OR "vendor registry"` or `site:sec.gov "EDGAR"`.
2. **Query the Portal's Own Native Search / API**: Direct registry lookups yield structured JSON/CSV and complete filing histories missed by Googlebot.
3. **Combine `site:` + `filetype:` + Institutional TLD Constraints**: Target `.gov`, `.edu`, `.org`, `.ac.uk`, `.europa.eu` to filter out low-quality commercial scrapers.

## 4. Safe Triage & Validation Workflow (`Local processing`)

When a promising PDF/CSV is discovered:
1. Check URL provenance (`osint-url` + domain verification—is it actually hosted on the official agency domain or a lookalike SEO mirror?).
2. Download inside an isolated research compartment (`curl -sSL --max-time 15` or isolated browser).
3. Hash immediately (`osint-hash`), inspect structure passively (`osint-meta` for `/Author`, `/Creator`, extension mismatches, or canary `/URI` tags), and verify date/signatures inside the document body rather than trusting search snippet dates alone!

## 5. Common Mistakes, Ethical Boundaries & Knowledge Check

- **Mistake**: Trusting an unofficial PDF mirror site (`pdf-archive-free.example`) without verifying the file hash or cross-checking the official agency portal.
- **Ethics**: Never use `filetype:` searches to hunt for accidentally exposed private HR files, medical records, or leaked credential lists (`ETHICS.md`).
- **Practical Lab**: Complete [`LAB-03-04`](../labs/lab-03-04-public-document-discovery-and-validation/README.md).
- **GOSI Alignment**: `GOSI-OBJ-03`, `GOSI-OBJ-06`.
- **Questions**:
  1. Why might a real scanned government permit PDF never appear in a `filetype:pdf "Permit 409"` web search?
  2. Why do direct government portal queries outperform general web search for corporate/court records?
- **References**:
  1. Google Search File Types Indexed (<https://developers.google.com/search/docs/crawling-indexing/indexable-file-types>, accessed 2026-12-16).

**Next Lesson**: [`03-07`: Historical Website Investigation](03-07-historical-website-investigation.md)
