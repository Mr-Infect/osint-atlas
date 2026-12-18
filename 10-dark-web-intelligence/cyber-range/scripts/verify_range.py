"""Automated end-to-end verification of all 8 Cyber Range endpoints (`127.0.0.1`)."""

from __future__ import annotations

import json
import threading
import urllib.request
from http.server import ThreadingHTTPServer

from range_server import build_service_payloads, make_handler  # type: ignore[import-not-found]


def main() -> int:
    payloads = build_service_payloads()
    srv = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(payloads))
    port = srv.server_address[1]
    th = threading.Thread(target=srv.serve_forever, daemon=True)
    th.start()
    try:
        for ep in ("/health", "/forum", "/search?q=riverwatch", "/exposure", "/feed", "/advisory", "/archive", "/blockchain", "/evidence"):
            with urllib.request.urlopen(f"http://127.0.0.1:{port}{ep}", timeout=3) as resp:  # noqa: S310
                assert resp.status == 200
                data = json.loads(resp.read().decode("utf-8"))
                assert isinstance(data, dict)
        print(f"[PASS] Verified all 8 Dark Web Cyber Range endpoints cleanly on 127.0.0.1:{port}.")
    finally:
        srv.shutdown()
        srv.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
