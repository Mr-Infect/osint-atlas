"""Automated verification script for LAB-04-03."""

from __future__ import annotations

import json
import threading
from pathlib import Path

from osint_atlas.api_collector import collect_paginated_api
from osint_atlas.lab_http_server import create_lab_server

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-04-03"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    server = create_lab_server(0, require_token="syn-atlas-token", simulate_429_once=True)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        # 1. Confirm 401 without token fails fast
        try:
            collect_paginated_api(
                f"http://127.0.0.1:{port}/api/v1/records?limit=2",
                output_dir=WORK_DIR / "bad",
                rps=20.0,
            )
            raise AssertionError("Expected 401 failure without token")
        except RuntimeError as exc:
            assert "401" in str(exc)

        # 2. Authenticated collection with 429 retry + cursor pagination
        pages = collect_paginated_api(
            f"http://127.0.0.1:{port}/api/v1/records?limit=2",
            output_dir=WORK_DIR,
            auth_token="syn-atlas-token",
            rps=20.0,
        )
        assert len(pages) == 2
        recs = []
        for p in pages:
            recs.extend(json.loads((WORK_DIR / "raw" / p.raw_file).read_text(encoding="utf-8"))["records"])
        assert len(recs) == 4
    finally:
        server.shutdown()
        server.server_close()

    print("[PASS] LAB-04-03 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
