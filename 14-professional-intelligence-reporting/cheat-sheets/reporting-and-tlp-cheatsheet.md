# Reporting & TLP 2.0 Cheat Sheet

## FIRST TLP 2.0 Quick Guide
- `TLP:CLEAR`: Unrestricted public distribution (`blogs`, `public Git repos`).
- `TLP:GREEN`: Trusted community & sector peers; NEVER post on public internet.
- `TLP:AMBER`: Recipient organization + affected clients needing action (`protect-to-mitigate`).
- `TLP:AMBER+STRICT`: Recipient organization ONLY (do not forward to clients/vendors).
- `TLP:RED`: Named individual meeting participants ONLY.

## Citation & Deterministic Render CLI (`Local processing`)
```bash
.venv/bin/osint-report-gen report_spec.json --evidence-json ev_reg.json --format html -o out.html
.venv/bin/osint-report-gen report_spec.json --format stix -o out.stix.json
```
