# LAB-03-01 Tasks

1. Run `setup_lab.py`.
2. Inspect `lab-work/lab-03-01/robots-sample.txt` (`Local processing` | `Read-only`).
3. Build a Google query from `query-spec-google.json`: `.venv/bin/osint-query --spec-file lab-work/lab-03-01/query-spec-google.json --json`.
4. Build a Brave query for the same requirement (`--engine brave --site northstar-group.example --filetype pdf --any-terms "audit,compliance" --exclude "careers"`).
5. Run `verify_lab.py`.
