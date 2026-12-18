# LAB-04-03 Expected Results

- Unauthenticated call raises `HTTP error 401` without retrying.
- Authenticated call recovers from `429`, fetches 2 pages (`4` records), writes `raw/page-001.json`, `raw/page-002.json`, and `collection-log.json`.
- `verify_lab.py` prints `[PASS] LAB-04-03 checks succeeded.`
