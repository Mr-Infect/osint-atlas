# Solution — LAB-05-02

```bash
# Command Type: Local processing
.venv/bin/python 05-digital-identity-investigations/labs/lab-05-02-entity-resolution-engineering/scripts/setup_lab.py
.venv/bin/osint-resolve lab-work/lab-05-02/records_blind.csv --threshold 0.72 -o lab-work/lab-05-02/pred-072.json
.venv/bin/osint-eval-linkage lab-work/lab-05-02/pred-072.json lab-work/lab-05-02/dataset/ground_truth_links.json
.venv/bin/python 05-digital-identity-investigations/labs/lab-05-02-entity-resolution-engineering/scripts/verify_lab.py
```
