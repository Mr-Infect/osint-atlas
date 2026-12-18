# Tasks — LAB-06-02

1. Run `.venv/bin/osint-temporal lab-work/lab-06-02/posts.json --bin-minutes 60 --z-threshold 2.5 -o lab-work/lab-06-02/temporal-60m.json --svg lab-work/lab-06-02/timeline.svg`.
2. Re-run with finer resolution `--bin-minutes 15` into `temporal-15m.json` and compare `burst_bins`.
3. Inspect `sync_events` showing sub-60-second hashtag synchronization waves.
4. Execute `verify_lab.py`.
