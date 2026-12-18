# Solution — LAB-06-02

```bash
# Command Type: Local processing
.venv/bin/python 06-social-media-intelligence/labs/lab-06-02-temporal-activity-analysis/scripts/setup_lab.py
.venv/bin/osint-temporal lab-work/lab-06-02/posts.json --bin-minutes 15 --z-threshold 2.5 -o lab-work/lab-06-02/temporal-15m.json --svg lab-work/lab-06-02/timeline.svg
.venv/bin/python 06-social-media-intelligence/labs/lab-06-02-temporal-activity-analysis/scripts/verify_lab.py
```
