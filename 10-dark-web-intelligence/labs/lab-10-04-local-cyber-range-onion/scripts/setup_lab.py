#!/usr/bin/env python3
"""Setup script for LAB-10-04: Isolated Cyber Range Evidence Acquisition."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-10-04"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-10-04-local-cyber-range-onion"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    import sys
    sys.path.insert(0, str(REPO_ROOT / "10-dark-web-intelligence" / "cyber-range" / "scripts"))
    from osint_atlas.dw_collector import collect_allowlisted
    import http.server, threading, range_server
    payloads = range_server.build_service_payloads()
    handler = range_server.make_handler(payloads)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = srv.server_address[1]
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    try:
        res = collect_allowlisted(f"http://127.0.0.1:{port}/exposure", query="example")
        (WORK_DIR / "captured_exposure.json").write_text(json.dumps(res, indent=2), encoding="utf-8")
    finally:
        srv.shutdown()
        srv.server_close()
    print(f"[{LAB_ID}] Collected allowlisted Cyber Range artifact at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
