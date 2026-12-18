# CAP-P4-01 Hints

- Visual cropping + mild brightness adjustments preserve `dHash`/`pHash` structure while breaking `SHA-256` completely.
- Shadows measuring equal to vertical object height require a 45-degree solar elevation—physically impossible at 01:30 AM local time!
- When `osint-ct` reports `6` distinct apex domains sharing one CDN SAN certificate (`serial 8811C`), verify whether `osint-infra-graph` isolates `greenmarket-coop.test` as a singleton.
- Check both `spf=pass` AND `DMARC alignment` inside `osint-eml` on `urgent_pump_notice.eml`.
