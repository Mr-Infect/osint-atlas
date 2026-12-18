# LAB-02-05 Solution

```bash
.venv/bin/python 02-privacy-and-operational-security/labs/lab-02-05-document-metadata-and-safe-handling/scripts/setup_lab.py
.venv/bin/osint-meta lab-work/lab-02-05/raw -r --json
.venv/bin/osint-redact strip lab-work/lab-02-05/raw/leaky-screenshot.png -o lab-work/lab-02-05/clean/clean-screenshot.png
.venv/bin/osint-redact strip lab-work/lab-02-05/raw/leaky-photo.jpg -o lab-work/lab-02-05/clean/clean-photo.jpg
.venv/bin/python 02-privacy-and-operational-security/labs/lab-02-05-document-metadata-and-safe-handling/scripts/verify_lab.py
```
