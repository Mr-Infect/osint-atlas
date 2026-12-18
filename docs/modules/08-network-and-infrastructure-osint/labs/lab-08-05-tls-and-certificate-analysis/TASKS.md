# LAB-08-05 Student Tasks

1. Initialize workspace with `scripts/setup_lab.py`.
2. Inspect generated artifacts inside `lab-work/lab-08-05/` using:

```bash
.venv/bin/osint-x509 --cert lab-work/lab-08-05/leaf_portal.pem --ca-bundle lab-work/lab-08-05/ca_chain.pem
```

3. Record analytical findings and run verification:

```bash
.venv/bin/python 08-network-and-infrastructure-osint/labs/lab-08-05-tls-and-certificate-analysis/scripts/verify_lab.py
```
