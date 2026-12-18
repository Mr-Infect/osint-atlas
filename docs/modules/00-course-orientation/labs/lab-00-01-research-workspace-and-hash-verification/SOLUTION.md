# Lab 00-01 Solution

```bash
# 1. Stage isolated lab copy (Environment modification)
.venv/bin/python 00-course-orientation/labs/lab-00-01-research-workspace-and-hash-verification/scripts/setup_lab.py

# 2. Inspect structural metadata safely (Local processing | Read-only)
.venv/bin/osint-meta lab-work/lab-00-01/evidence -r --json

# 3. Verify SHA-256 checksums against baseline (Local processing | Read-only)
.venv/bin/osint-hash --verify lab-work/lab-00-01/SHA256SUMS --base-dir lab-work/lab-00-01/evidence
echo "Exit code: $?"

# 4. Run automated lab verifier (Local processing | Read-only)
.venv/bin/python 00-course-orientation/labs/lab-00-01-research-workspace-and-hash-verification/scripts/verify_lab.py
```

**Analytical Finding**: `notice-attachment.txt` is actually a PDF (`%PDF-1.4`) disguised with a `.txt` extension—a classic reason never to double-click unverified artifacts in a desktop GUI. `tampered-note.txt` failed SHA-256 verification because its contents differ from the original acquisition digest recorded in `SHA256SUMS`.
