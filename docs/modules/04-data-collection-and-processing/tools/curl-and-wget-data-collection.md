# Tool Extension Guide: `curl` & `wget` for Data Collection

For full installation, architecture, proxy options, and flag references, see existing guides:
- [`curl` (Module 02)](../../02-privacy-and-operational-security/tools/curl.md) & [`curl` (Module 03)](../../03-advanced-search-and-discovery/tools/curl.md)
- [`wget` (Module 03)](../../03-advanced-search-and-discovery/tools/wget.md)

## Module 04 Collection Extensions
- **Content Negotiation**: `curl -sS -H "Accept: application/json" --max-time 10 http://127.0.0.1:8781/api/v1/notices`
- **Polite WARC Preservation (`Local processing` / authorized target)**:
  `wget --warc-file=case-capture --wait=2 --random-wait --timeout=15 --tries=2 -P raw/ http://127.0.0.1:8786/`
- **Never** omit `--max-time` / `--timeout` in scripted collectors.
