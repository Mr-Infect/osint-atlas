# Lab 00-02 Tasks

1. Run `setup_lab.py` to initialize `lab-work/lab-00-02/` with `evidence/raw/` fixtures and starter notebook templates.
2. Generate `manifest.json` using `.venv/bin/osint-manifest create lab-work/lab-00-02/evidence/raw --case-id CASE-2026-ATLAS-002 --collector analyst-01` (`Local processing`).
3. Verify the manifest using `.venv/bin/osint-manifest verify lab-work/lab-00-02/evidence/raw/manifest.json` (`Read-only`).
4. Update `lab-work/lab-00-02/01-collection-log.md` with the generated SHA-256 hashes and UTC timestamp, then run `scripts/verify_lab.py`.
