# Objectives — LAB-05-02

1. Execute deterministic blind record linkage on a `500`-record multi-source CSV without ground-truth label leakage.
2. Sweep decision thresholds (`0.55`, `0.72`, `0.85`) and compare precision, recall, and F1 metrics.
3. Diagnose sample false positives emitted by `--include-review` vs strict auto-link thresholds.
