# Expected Results — CAP-P3-01

- **Raw Integrity**: `manifest.json` passes `verify_hash_list` with 0 errors across API JSON pages + HTML directory snapshot.
- **Corporate Status**: Active compliance confirmed (`2026-11-01T00:00:00Z`), exposing `Suspended` alert as stale `2022` historical cache.
- **Identity & Impersonation**: `ID-01` <-> `ID-02` linked cleanly (`High Confidence`); `ID-03` excluded as innocent collision; `ID-04` (`tender-kestrel-audit.example`) flagged as active brand impersonation (`High Confidence`).
- **SOCMINT**: `#KestrelDelay` trace exposes newly created coordinated accounts repeating template claims linking to stale `2022` filings (`Moderate–High Confidence` coordinated amplification; falsified active default claim `High Confidence`).
