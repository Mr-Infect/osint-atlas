# Tool Guide: Common Crawl

- **Tool Name**: Common Crawl (CDXJ Index & S3 WARC Corpus)
- **Purpose**: Open, non-profit monthly web crawl datasets exposing SURT-keyed CDXJ index APIs (`https://index.commoncrawl.org/{CRAWL_ID}-index`) and byte-range-accessible ISO 28500 WARC files.
- **Official Documentation**: <https://commoncrawl.org/overview> | Collections list: <https://index.commoncrawl.org/collinfo.json>
- **License**: Open public access under Common Crawl Terms of Use.
- **Architecture**: Split into monthly/periodic crawls (`CC-MAIN-YYYY-WW`). Each CDXJ line gives `filename`, byte `offset`, and `length` so analysts can download exact compressed WARC slices without mirroring terabytes.
- **Practical Companion**: `osint-archive cdx <file.cdxj>` and `osint-archive warc <file.warc>`.
- **Limitations & When NOT to Use**: Crawl breadth favors linked public pages rather than deep form-driven portals; querying only one crawl collection misses prior months.
- **Associated Labs**: `LAB-03-03` (`GOSI-OBJ-03`).
- **Last Verified Date**: `2026-12-16`
