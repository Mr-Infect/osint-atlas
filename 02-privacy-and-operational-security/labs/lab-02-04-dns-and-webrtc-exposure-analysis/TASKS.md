# LAB-02-04 Tasks

1. Run `setup_lab.py`.
2. Run `.venv/bin/osint-dnslog lab-work/lab-02-04/sanitized-dns.log --json` (`Local processing` | `Read-only`).
3. Inspect `lab-work/lab-02-04/webrtc-ice-candidates.json` and identify the `srflx` candidate exposing a documentation WAN IP (`198.51.100.25`) vs. LAN host IP (`192.168.1.44`).
4. Run `verify_lab.py`.
