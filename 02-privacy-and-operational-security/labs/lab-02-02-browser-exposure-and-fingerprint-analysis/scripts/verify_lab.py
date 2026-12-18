"""Automated verification script for LAB-02-02."""

from __future__ import annotations

import json
import threading
import urllib.request
from pathlib import Path

from osint_atlas.exposure_server import create_server
from osint_atlas.http_analyzer import analyze_headers, parse_headers_input

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-02-02"


def main() -> int:
    leaky = analyze_headers(parse_headers_input(WORK_DIR / "sample-headers.json"))
    hardened = analyze_headers(parse_headers_input(WORK_DIR / "hardened-headers.json"))
    assert leaky.estimated_exposure_level == "HIGH"
    assert hardened.estimated_exposure_level == "LOW"

    # Spin up ephemeral 127.0.0.1 server on port 0 (auto-assigned) to test live reflection
    server = create_server(0)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        req = urllib.request.Request(
            f"http://127.0.0.1:{port}/api/headers",
            headers={"User-Agent": "OSINT-ATLAS-Lab-Check/1.0", "Accept-Language": "en-US,en;q=0.5"},
        )
        with urllib.request.urlopen(req, timeout=5) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
        assert payload["client_ip"] == "127.0.0.1"
        assert payload["headers"]["User-Agent"] == "OSINT-ATLAS-Lab-Check/1.0"
    finally:
        server.shutdown()
        server.server_close()

    print("[PASS] LAB-02-02 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
