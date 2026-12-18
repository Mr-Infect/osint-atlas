# LAB-08-04 Student Tasks

1. Initialize workspace with `scripts/setup_lab.py`.
2. Inspect generated artifacts inside `lab-work/lab-08-04/` using:

```bash
.venv/bin/osint-asn bgp lab-work/lab-08-04/bgp_routes.json --roa lab-work/lab-08-04/rpki_roas.json
```

3. Record analytical findings and run verification:

```bash
.venv/bin/python 08-network-and-infrastructure-osint/labs/lab-08-04-asn-and-bgp-analysis/scripts/verify_lab.py
```
