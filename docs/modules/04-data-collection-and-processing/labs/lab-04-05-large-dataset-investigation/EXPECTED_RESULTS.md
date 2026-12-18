# LAB-04-05 Expected Results

- `bulk-100k.csv` contains exactly `100,000` data rows (plus header).
- `osint-csv-clean` collapses deliberate duplicates and detects conflicting status rows.
- Indexed SQLite queries compute counts by `status` and filter `noise` vs. `civic` records in under 2 seconds.
- `verify_lab.py` prints `[PASS] LAB-04-05 checks succeeded.`
