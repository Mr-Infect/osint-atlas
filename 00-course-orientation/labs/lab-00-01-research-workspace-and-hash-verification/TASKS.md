# Lab 00-01 Tasks

1. Run `python3 00-course-orientation/labs/lab-00-01-research-workspace-and-hash-verification/scripts/setup_lab.py` from the repository root (`Environment modification`).
2. Run `.venv/bin/osint-meta lab-work/lab-00-01/evidence -r --json` (`Local processing` | `Read-only`). Identify which file triggers an extension mismatch warning.
3. Run `.venv/bin/osint-hash --verify lab-work/lab-00-01/SHA256SUMS --base-dir lab-work/lab-00-01/evidence` (`Local processing` | `Read-only`). Record which file passes and which fails verification.
4. Run the automated lab verification script: `.venv/bin/python 00-course-orientation/labs/lab-00-01-research-workspace-and-hash-verification/scripts/verify_lab.py`.
