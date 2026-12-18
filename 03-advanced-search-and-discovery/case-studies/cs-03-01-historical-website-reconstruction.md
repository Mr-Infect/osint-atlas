# Case Study 03-01: Historical Website Evidence Reconstruction (Reconstructed Educational Scenario)

- **Case Study ID**: `cs-03-01`
- **Classification**: Reconstructed educational scenario (`northstar-group.example`)
- **Primary Concept**: Using CDX status transitions and content digests to separate deleted genuine statements from post-expiration domain repurposing.

## 1. Background & Investigation Requirements
A compliance review needed to establish whether **Northstar Group (fictional)** advertised a specific medical-device certification on `northstar-group.example/compliance.html` in 2024, even though the live URL in December 2026 returned `404 Not Found`.

## 2. Methodology & Evidence
1. Queried Wayback CDX index (`osint-archive cdx`) across 2023–2026:
   - `2023-06-15`: `HTTP 200`, digest `DIGEST-A`
   - `2024-04-10`: `HTTP 200`, digest `DIGEST-B` (content changed!)
   - `2024-09-02`: `HTTP 200`, digest `DIGEST-B` (unchanged)
   - `2025-11-18`: `HTTP 404`, digest `DIGEST-C`
   - `2026-08-01`: `HTTP 301` redirect to `promo-parked.example`
2. Extracted raw WARC response for `2024-04-10` (`osint-archive warc`), revealing an explicit notice stating *"ISO-13485 audit pending — not yet certified"* (`B1`).

## 3. Alternative Explanations & Findings
- **Hypothesis A**: The site never mentioned ISO-13485 (refuted by preserved `DIGEST-B` WARC response).
- **Hypothesis B**: Northstar claimed active certification in 2024 (refuted—text explicitly marked audit *pending*, contradicting a secondary press blog that misquoted it!).
- **Confidence**: High.
- **Limitations**: Synthetic scenario; real Wayback gaps can occur if `robots.txt` excluded crawls during intermediate months.

## 4. Lessons Learned & References
1. Always inspect **content digest changes** and raw WARC/HTML payloads rather than trusting second-hand summaries or post-2026 `301` redirects.
2. **References**: pywb CDX Server API (<https://github.com/webrecorder/pywb/wiki/CDX-Server-API>, accessed 2026-12-16); IIPC WARC 1.1 (<https://iipc.github.io/warc-specifications/specifications/warc-format/warc-1.1/>, accessed 2026-12-16).
