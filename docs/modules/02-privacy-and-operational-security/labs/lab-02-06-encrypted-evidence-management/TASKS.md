# LAB-02-06 Tasks

1. Run `setup_lab.py` to stage `lab-work/lab-02-06/evidence/`.
2. Create `manifest.json`: `.venv/bin/osint-manifest create lab-work/lab-02-06/evidence --case-id CASE-2026-ENC-06 --collector analyst-01`.
3. Create archive: `tar -czf lab-work/lab-02-06/evidence.tar.gz -C lab-work/lab-02-06 evidence`.
4. Encrypt archive with GnuPG (`Local processing` | `Environment modification`):
   `gpg --batch --yes --passphrase "atlas-lab-demo-passphrase" --symmetric --cipher-algo AES256 -o lab-work/lab-02-06/evidence.tar.gz.gpg lab-work/lab-02-06/evidence.tar.gz`
5. Decrypt to `lab-work/lab-02-06/restored/` and verify `osint-manifest verify lab-work/lab-02-06/restored/evidence/manifest.json`.
6. Run `verify_lab.py`.
