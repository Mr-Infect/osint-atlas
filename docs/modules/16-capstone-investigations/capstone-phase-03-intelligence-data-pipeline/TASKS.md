# Student Investigation Tasks — CAP-P3-01

1. **PIR & OPSEC Charter**: Document authorized targets (`127.0.0.1` simulated server + local `lab-work/capstone-phase-03/fixtures`) and prohibited actions.
2. **Evidence Acquisition (`Module 04`)**: Collect paginated API JSON pages (`/api/v1/corporate-records`, token `cap-p3-token`) + HTML org directory (`/org`) safely, compute SHA-256 hashes, and generate `raw/manifest.json`.
3. **Normalization & Discrepancy Audit (`Module 04`)**: Clean `identities_raw.csv` (`osint-csv-clean`), extract HTML directory JSON-LD (`osint-extract`), normalize mixed timestamps (`osint-time`), and verify `Kestrel Meridian Audit` active status vs stale `2021` cached notices.
4. **Entity Resolution & Collision Rejection (`Module 05`)**: Run `osint-resolve --include-review`, verify `ID-01` <-> `ID-02` (`Elena Lindqvist`, `@kestrel-audit.example`), reject collision `ID-03` (`@nordic-foss.example`, `birth_year 1973`), and flag impersonator `ID-04` (`tender-kestrel-audit.example`, RDAP age `4 days`).
5. **SOCMINT Triangulation (`Module 06`)**: Run `osint-graph`, `osint-temporal`, and `osint-narrative` on `social_posts.json` and `social_edges.json`. Trace the `#KestrelDelay` origin post `SOC-P01` back to falsified outdated `2022` filing confusion vs current `ACTIVE` corporate status.
6. **Analytical Synthesis & Redaction**: Write `intelligence-report.md` summarizing PIR findings, ACH table, alternative hypotheses, confidence levels, and bystander PII masking.
7. **Verification**: Run `scripts/verify_lab.py`.
