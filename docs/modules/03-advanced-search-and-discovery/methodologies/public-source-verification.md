# Methodology: Public Source Verification

1. **Separate Discovery from Validation**: Never cite a search snippet without retrieving and reading the underlying primary record.
2. **Check Origin & Canonical URL**: Unwrap redirects (`osint-url`) and confirm domain authenticity.
3. **Verify Timestamps**: Cross-check article dates against HTTP headers, PDF `/CreationDate`, and CDX first-seen timestamps.
4. **Trace Independence (`osint-cite`)**: Collapse syndicated copies and copycat blogs onto their single `origin_id`.
5. **Run Negative Searches**: Explicitly query for retractions, corrections, or official denials before assigning High confidence.
