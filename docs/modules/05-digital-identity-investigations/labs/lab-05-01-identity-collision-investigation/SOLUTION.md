# Solution — LAB-05-01

```bash
# Command Type: Local processing
.venv/bin/python 05-digital-identity-investigations/labs/lab-05-01-identity-collision-investigation/scripts/setup_lab.py
.venv/bin/osint-resolve lab-work/lab-05-01/candidate_profiles.csv --threshold 0.72 --include-review -o lab-work/lab-05-01/resolved.json
.venv/bin/python 05-digital-identity-investigations/labs/lab-05-01-identity-collision-investigation/scripts/verify_lab.py
```

`P-01` and `P-02` match cleanly after canonicalizing `+audit` and `_` vs `.` delimiters, while `P-03` and `P-04` trigger explicit conflict penalties preventing false attribution.
