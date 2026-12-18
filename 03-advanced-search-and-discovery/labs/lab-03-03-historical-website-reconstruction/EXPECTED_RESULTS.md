# LAB-03-03 Expected Results

- `wayback-cdx.json`: `total_captures = 5`, `unique_digests = 4` (or 3 distinct body states + 301), transitions `20230615090000:200 -> 20251118120000:404 -> 20260801150000:301`.
- `sample-capture.warc`: 3 WARC records (`warcinfo`, `request`, `response`).
- `verify_lab.py` exits `0` and prints `[PASS] LAB-03-03 checks succeeded.`
