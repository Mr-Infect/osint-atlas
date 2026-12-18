"""Automated verification script for LAB-02-03."""

from __future__ import annotations

import threading
import urllib.request
from pathlib import Path

from osint_atlas.exposure_server import create_server
from osint_atlas.http_analyzer import analyze_headers, parse_headers_input

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-02-03"


def main() -> int:
    rep = analyze_headers(parse_headers_input(WORK_DIR / "tracking-response.txt"))
    headers_flagged = {f.header for f in rep.findings}
    assert "Cookie / If-None-Match" in headers_flagged
    assert "Set-Cookie" in headers_flagged

    server = create_server(0)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/tracker", timeout=5) as r1:
            set_cookie = r1.headers.get("Set-Cookie", "")
            etag = r1.headers.get("ETag", "")
            body1 = r1.read().decode("utf-8")
        assert "atlas_sid=syn-" in set_cookie
        assert etag.startswith('"etag-')
        assert "localStorage" in body1

        cookie_pair = set_cookie.split(";", 1)[0]
        req2 = urllib.request.Request(
            f"http://127.0.0.1:{port}/tracker",
            headers={"Cookie": cookie_pair, "If-None-Match": etag},
        )
        with urllib.request.urlopen(req2, timeout=5) as r2:
            body2 = r2.read().decode("utf-8")
        assert cookie_pair.split("=", 1)[1] in body2
        assert etag.strip('"') in body2
    finally:
        server.shutdown()
        server.server_close()

    print("[PASS] LAB-02-03 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
