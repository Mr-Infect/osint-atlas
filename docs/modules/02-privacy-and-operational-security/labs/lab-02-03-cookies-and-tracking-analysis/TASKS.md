# LAB-02-03 Tasks

1. Run `setup_lab.py`.
2. Run `.venv/bin/osint-headers lab-work/lab-02-03/tracking-response.txt` (`Local processing` | `Read-only`).
3. (Optional interactive browser/curl step) Start `osint-exposure-server`, open `http://127.0.0.1:8765/tracker` in DevTools (Storage/Application tab + Network tab), reload once, and note the echoed `Cookie:` and `ETag:` vs. `localStorage.atlas_synthetic_uid`.
4. Run `verify_lab.py`.
