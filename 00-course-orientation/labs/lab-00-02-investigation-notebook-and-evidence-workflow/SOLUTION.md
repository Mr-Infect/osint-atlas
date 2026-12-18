# Lab 00-02 Solution

```bash
# 1. Initialize case workspace (Environment modification)
.venv/bin/python 00-course-orientation/labs/lab-00-02-investigation-notebook-and-evidence-workflow/scripts/setup_lab.py

# 2. Generate evidence manifest (Local processing)
.venv/bin/osint-manifest create lab-work/lab-00-02/evidence/raw --case-id CASE-2026-ATLAS-002 --collector analyst-01

# 3. Verify integrity (Local processing | Read-only)
.venv/bin/osint-manifest verify lab-work/lab-00-02/evidence/raw/manifest.json

# 4. Run automated lab verification
.venv/bin/python 00-course-orientation/labs/lab-00-02-investigation-notebook-and-evidence-workflow/scripts/verify_lab.py
```
