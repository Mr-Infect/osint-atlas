"""Automated verification script for LAB-04-04."""

from __future__ import annotations

import json
import re
import threading
import urllib.request
from pathlib import Path

from osint_atlas.lab_http_server import create_lab_server

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-04-04"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    server = create_lab_server(0)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/dynamic", timeout=5) as resp:
            static_html = resp.read().decode("utf-8")
        assert "Loading..." in static_html
        assert "Northwind Civic Transit" not in static_html

        m = re.search(r"fetch\('([^']+)'\)", static_html)
        assert m is not None, "Could not locate fetch() endpoint in JS"
        xhr_path = m.group(1)

        with urllib.request.urlopen(f"http://127.0.0.1:{port}{xhr_path}", timeout=5) as api_resp:
            payload = json.loads(api_resp.read().decode("utf-8"))
        assert len(payload["items"]) == 2
        assert payload["items"][0]["name"] == "Northwind Civic Transit"
        (WORK_DIR / "dynamic-extracted.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    finally:
        server.shutdown()
        server.server_close()

    print("[PASS] LAB-04-04 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
