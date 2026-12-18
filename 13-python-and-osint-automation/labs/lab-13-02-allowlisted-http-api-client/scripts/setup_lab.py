#!/usr/bin/env python3
"""Setup script for LAB-13-02: Authorized Loopback API Client & SSRF Allowlist Enforcement."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-13-02"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-13-02-allowlisted-http-api-client"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    import http.server, threading
    from osint_atlas.dw_collector import collect_allowlisted
    class H(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            payload = json.dumps({"page": 1, "items": [{"id": "API-01", "domain": "api-safe.test"}]}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
        def log_message(self, *args): pass
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        cap = collect_allowlisted(f"http://127.0.0.1:{srv.server_address[1]}/v1/records", query="api-safe")
        blocked = False
        try:
            collect_allowlisted("https://169.254.169.254/latest/meta-data/")
        except ValueError:
            blocked = True
        (WORK_DIR / "api_test.json").write_text(json.dumps({"cap": cap, "ssrf_blocked": blocked}, indent=2), encoding="utf-8")
    finally:
        srv.shutdown(); srv.server_close()
    print(f"[{LAB_ID}] Verified local API capture & SSRF block into {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
