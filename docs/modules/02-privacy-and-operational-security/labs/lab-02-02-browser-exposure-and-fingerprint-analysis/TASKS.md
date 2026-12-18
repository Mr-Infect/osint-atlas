# LAB-02-02 Tasks

1. Run `setup_lab.py` to stage fixtures in `lab-work/lab-02-02/`.
2. Analyze the leaky capture: `.venv/bin/osint-headers lab-work/lab-02-02/sample-headers.json` (`Local processing` | `Read-only`).
3. Analyze the hardened profile capture: `.venv/bin/osint-headers lab-work/lab-02-02/hardened-headers.json` (`Local processing` | `Read-only`).
4. (Optional interactive check) Start `osint-exposure-server --port 8765`, inspect `http://127.0.0.1:8765/` and `curl -s http://127.0.0.1:8765/api/headers`, then press `Ctrl+C`.
5. Run `verify_lab.py`.
