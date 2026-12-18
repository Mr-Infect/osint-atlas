# LAB-04-02 Solution

```bash
.venv/bin/python 04-data-collection-and-processing/labs/lab-04-02-structured-data-extraction/scripts/setup_lab.py
.venv/bin/osint-json-norm lab-work/lab-04-02/entities.json --record-path entities --format jsonl -o lab-work/lab-04-02/entities-flat.jsonl
.venv/bin/osint-csv-clean lab-work/lab-04-02/vendors.csv --dedup-key entity_id -o lab-work/lab-04-02/vendors-clean.csv
.venv/bin/python 04-data-collection-and-processing/labs/lab-04-02-structured-data-extraction/scripts/verify_lab.py
```
