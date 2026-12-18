# Expected Results — LAB-06-02

- At `--bin-minutes 15`, `burst_bins` detects statistically anomalous windows (`z >= 2.5`) covering both `#GridAudit2026` and `#TransitUpdate`.
- `sync_events` identifies `>= 5` synchronized bursts involving `>= 8` distinct accounts inside 60-second slots.
- Valid SVG timeline written to `lab-work/lab-06-02/timeline.svg`.
