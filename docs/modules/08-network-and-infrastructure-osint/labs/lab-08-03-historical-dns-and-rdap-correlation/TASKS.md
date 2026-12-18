# LAB-08-03 Student Tasks

1. Initialize workspace with `scripts/setup_lab.py`.
2. Inspect generated artifacts inside `lab-work/lab-08-03/` using:

```bash
.venv/bin/osint-rdap lab-work/lab-08-03/rdap_records.json && .venv/bin/osint-infra-time --dns lab-work/lab-08-03/historical_dns.json --rdap lab-work/lab-08-03/rdap_records.json
```

3. Record analytical findings and run verification:

```bash
.venv/bin/python 08-network-and-infrastructure-osint/labs/lab-08-03-historical-dns-and-rdap-correlation/scripts/verify_lab.py
```
