# LAB-03-04 Solution

```bash
.venv/bin/python 03-advanced-search-and-discovery/labs/lab-03-04-public-document-discovery-and-validation/scripts/setup_lab.py
.venv/bin/osint-rss --input-file lab-work/lab-03-04/public-notices-feed.xml --input-file lab-work/lab-03-04/notices-atom.xml --json
.venv/bin/osint-meta lab-work/lab-03-04/tender-2026-44.pdf --json
.venv/bin/python 03-advanced-search-and-discovery/labs/lab-03-04-public-document-discovery-and-validation/scripts/verify_lab.py
```
