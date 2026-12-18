# LAB-04-01 Expected Results

- `/legacy-notice` returns `302` with `Location: /api/v1/records`.
- `/api/v1/records` simulates one `429` with `Retry-After: 0` before serving 2 paginated JSON pages (`4` total records).
- `verify_lab.py` prints `[PASS] LAB-04-01 checks succeeded.`
