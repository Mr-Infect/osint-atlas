# Lab 00-01 Assessment Rubric

| Criterion | Weight | Verification Method |
|---|---|---|
| Workspace initialized in `lab-work/lab-00-01` without modifying `fixtures/` | 20% | `verify_lab.py` |
| Disguised PDF signature detected via `osint-meta` | 40% | `verify_lab.py` JSON assertion |
| Tampered file detected via `osint-hash --verify` (exit code `2`) | 40% | `verify_lab.py` exit-code & message assertion |
