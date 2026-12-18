"""Automated verification script for LAB-04-01."""

from __future__ import annotations

import json
import threading
import urllib.error
import urllib.request
from pathlib import Path

from osint_atlas.api_collector import collect_paginated_api
from osint_atlas.lab_http_server import create_lab_server

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-04-01"


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req: object, fp: object, code: int, msg: str, headers: object, newurl: str) -> None:
        return None


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    server = create_lab_server(0, simulate_429_once=True)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        opener = urllib.request.build_opener(_NoRedirect())
        try:
            opener.open(f"http://127.0.0.1:{port}/legacy-notice", timeout=5)
            raise AssertionError("Expected 302 HTTPError")
        except urllib.error.HTTPError as err:
            assert err.code == 302
            assert err.headers.get("Location") == "/api/v1/records"

        try:
            urllib.request.urlopen(f"http://127.0.0.1:{port}/nonexistent", timeout=5)
            raise AssertionError("Expected 404")
        except urllib.error.HTTPError as err:
            assert err.code == 404

        pages = collect_paginated_api(
            f"http://127.0.0.1:{port}/api/v1/records?limit=2",
            output_dir=WORK_DIR,
            rps=20.0,
        )
        assert len(pages) == 2
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/org", timeout=5) as hr:
            assert hr.headers.get("Content-Type", "").startswith("text/html")
        (WORK_DIR / "http-audit.json").write_text(
            json.dumps({"pages": len(pages), "status": "ok"}, indent=2),
            encoding="utf-8",
        )
    finally:
        server.shutdown()
        server.server_close()

    print("[PASS] LAB-04-01 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
