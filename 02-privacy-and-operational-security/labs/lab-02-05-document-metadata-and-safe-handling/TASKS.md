# LAB-02-05 Tasks

1. Run `setup_lab.py` to generate synthetic `leaky-screenshot.png`, `leaky-photo.jpg`, and `invoice-notice.pdf` inside `lab-work/lab-02-05/raw/`.
2. Inspect all raw files with `.venv/bin/osint-meta lab-work/lab-02-05/raw -r --json` (`Local processing` | `Read-only`).
3. Check `invoice-notice.pdf` passively for `/OpenAction` and `/URI` callbacks (`grep -aEo '/(OpenAction|URI)[^\r\n]*' lab-work/lab-02-05/raw/invoice-notice.pdf`).
4. Strip metadata from copies into `lab-work/lab-02-05/clean/`:
   - `.venv/bin/osint-redact strip lab-work/lab-02-05/raw/leaky-screenshot.png -o lab-work/lab-02-05/clean/clean-screenshot.png`
   - `.venv/bin/osint-redact strip lab-work/lab-02-05/raw/leaky-photo.jpg -o lab-work/lab-02-05/clean/clean-photo.jpg`
5. Re-run `osint-meta` on `clean/` and execute `verify_lab.py`.
