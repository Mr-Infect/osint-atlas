# Methodology: Historical Website Research

1. **Query CDX/CDXJ Indexes First**: Use Wayback Machine CDX and Common Crawl CDXJ (`osint-archive cdx`) to map all capture timestamps, HTTP status codes, and payload digests.
2. **Collapse Identical Captures**: Inspect only timestamps where `digest` or `status` changed.
3. **Spot Ownership Transitions**: Treat `200 -> 404 -> 301 -> 200` gaps as potential domain drop/re-registration boundaries requiring RDAP/CT corroboration before attributing old claims to new owners.
4. **Preserve Raw Snapshots**: Save raw HTML (`id_` modifier or WARC record) and compute SHA-256 hashes (`osint-manifest`).
