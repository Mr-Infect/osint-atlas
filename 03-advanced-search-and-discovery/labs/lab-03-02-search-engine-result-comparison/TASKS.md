# LAB-03-02 Tasks

1. Run `setup_lab.py`.
2. Run `.venv/bin/osint-search-compare lab-work/lab-03-02/serp-google.json lab-work/lab-03-02/serp-bing.json lab-work/lab-03-02/serp-brave.json --json` (`Local processing` | `Read-only`).
3. Observe how `osint-url` inside `osint-search-compare` deduplicates `google.com/url?q=...&utm_source=news` onto the exact same canonical URL returned by Bing.
4. Run `verify_lab.py`.
