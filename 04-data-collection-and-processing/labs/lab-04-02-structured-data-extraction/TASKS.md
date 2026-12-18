# LAB-04-02 Tasks

1. Run `setup_lab.py`.
2. Extract HTML & XML:
   - `.venv/bin/osint-extract html lab-work/lab-04-02/registry-page.html`
   - `.venv/bin/osint-extract xml lab-work/lab-04-02/filings.xml --tag filing`
3. Flatten nested JSON: `.venv/bin/osint-json-norm lab-work/lab-04-02/entities.json --record-path entities --format jsonl -o lab-work/lab-04-02/entities-flat.jsonl`.
4. Clean CSV: `.venv/bin/osint-csv-clean lab-work/lab-04-02/vendors.csv --dedup-key entity_id -o lab-work/lab-04-02/vendors-clean.csv --json`.
5. Run `verify_lab.py`.
