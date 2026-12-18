# LAB-04-05 Tasks

1. Run `setup_lab.py` to generate `lab-work/lab-04-05/bulk-100k.csv` (100,000 rows).
2. Clean and deduplicate: `.venv/bin/osint-csv-clean lab-work/lab-04-05/bulk-100k.csv --dedup-key entity_id -o lab-work/lab-04-05/clean-100k.csv --json`.
3. Run `verify_lab.py` to ingest into indexed SQLite, validate conflict/invalid-timestamp detection, and execute summary aggregations.
