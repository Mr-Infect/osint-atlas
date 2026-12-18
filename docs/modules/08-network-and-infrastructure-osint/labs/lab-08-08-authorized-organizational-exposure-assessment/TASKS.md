# LAB-08-08 Student Tasks

1. Initialize workspace with `scripts/setup_lab.py`.
2. Inspect generated artifacts inside `lab-work/lab-08-08/` using:

```bash
.venv/bin/osint-asn inventory-audit lab-work/lab-08-08/cloud_inventory.json && .venv/bin/osint-infra-graph --inventory lab-work/lab-08-08/cloud_inventory.json --export-json lab-work/lab-08-08/graph.json --graphml lab-work/lab-08-08/graph.graphml --svg lab-work/lab-08-08/graph.svg
```

3. Record analytical findings and run verification:

```bash
.venv/bin/python 08-network-and-infrastructure-osint/labs/lab-08-08-authorized-organizational-exposure-assessment/scripts/verify_lab.py
```
