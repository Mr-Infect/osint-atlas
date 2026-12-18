# Lab 01-01 Solution

```bash
# 1. Stage lab files (Environment modification)
.venv/bin/python 01-intelligence-fundamentals/labs/lab-01-01-admiralty-grading-and-ach-triage/scripts/setup_lab.py

# 2. Score ACH matrix (Local processing | Read-only)
.venv/bin/python 01-intelligence-fundamentals/scripts/ach_scorer.py lab-work/lab-01-01/ach-matrix.json

# 3. Run automated verifier (Local processing | Read-only)
.venv/bin/python 01-intelligence-fundamentals/labs/lab-01-01-admiralty-grading-and-ach-triage/scripts/verify_lab.py
```

**Analytical Conclusion**: `E-01` (anonymous paste) and its copycat feed (`E-03`) reflect circular reporting (`F4`). Primary DNS/TXT ownership verification (`E-04`, `A1`) and official vendor notice (`E-05`, `B1`) refute `H1` and `H3`, leaving `H2` as the strongest hypothesis (Moderate-to-High confidence; gap: confirm change-ticket ID directly with IT operations).
