# LAB-03-04 Tasks

1. Run `setup_lab.py`.
2. Collect and deduplicate both feeds: `.venv/bin/osint-rss --input-file lab-work/lab-03-04/public-notices-feed.xml --input-file lab-work/lab-03-04/notices-atom.xml --json`.
3. Inspect the discovered PDF fixture: `.venv/bin/osint-meta lab-work/lab-03-04/tender-2026-44.pdf --json`.
4. Run `verify_lab.py`.
