# LAB-02-06 Solution

```bash
.venv/bin/python 02-privacy-and-operational-security/labs/lab-02-06-encrypted-evidence-management/scripts/setup_lab.py
.venv/bin/osint-manifest create lab-work/lab-02-06/evidence --case-id CASE-2026-ENC-06 --collector analyst-01
tar -czf lab-work/lab-02-06/evidence.tar.gz -C lab-work/lab-02-06 evidence
gpg --batch --yes --passphrase "atlas-lab-demo-passphrase" --symmetric --cipher-algo AES256 -o lab-work/lab-02-06/evidence.tar.gz.gpg lab-work/lab-02-06/evidence.tar.gz
mkdir -p lab-work/lab-02-06/restored
gpg --batch --yes --passphrase "atlas-lab-demo-passphrase" --decrypt -o lab-work/lab-02-06/restored/evidence.tar.gz lab-work/lab-02-06/evidence.tar.gz.gpg
tar -xzf lab-work/lab-02-06/restored/evidence.tar.gz -C lab-work/lab-02-06/restored
.venv/bin/python 02-privacy-and-operational-security/labs/lab-02-06-encrypted-evidence-management/scripts/verify_lab.py
```
