# LAB-03-01 Solution

```bash
.venv/bin/python 03-advanced-search-and-discovery/labs/lab-03-01-advanced-search-query-construction/scripts/setup_lab.py
.venv/bin/osint-query --spec-file lab-work/lab-03-01/query-spec-google.json
.venv/bin/osint-query --engine brave --site northstar-group.example --filetype pdf --any-terms "audit,compliance" --exclude "careers"
.venv/bin/python 03-advanced-search-and-discovery/labs/lab-03-01-advanced-search-query-construction/scripts/verify_lab.py
```
