"""Isolated 8-service HTTP synthetic Dark Web Cyber Range server (`127.0.0.1` only)."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

RANGE_DIR = Path(__file__).resolve().parent.parent
M10_DS = RANGE_DIR.parent / "datasets"


def build_service_payloads() -> dict[str, object]:
    """Load deterministic fixtures powering all 8 isolated Cyber Range services."""
    forum = json.loads((M10_DS / "synthetic_forum.json").read_text("utf-8"))
    advisories = json.loads((M10_DS / "synthetic_advisories.json").read_text("utf-8"))
    stix = json.loads((M10_DS / "synthetic_stix_bundle.json").read_text("utf-8"))
    chain = json.loads((M10_DS / "synthetic_blockchain.json").read_text("utf-8"))
    search = json.loads((RANGE_DIR / "datasets" / "search_index.json").read_text("utf-8"))

    sample_doc = b"OSINT-ATLAS Verified Educational Advisory Notice 2026-12-06\n"
    return {
        "/health": {"status": "healthy", "services": 8, "binding": "127.0.0.1", "offline_safe": True},
        "/forum": forum,
        "/search": search,
        "/exposure": {
            "notices": [
                {
                    "org": "riverwatch.example",
                    "claimed_date": "2026-12-04T11:15:00Z",
                    "claimed_records": 85000,
                    "status": "CONTRADICTED_LEGACY_RECYCLE",
                    "note": "ZERO real credentials stored; column schema matches closed 2021 fixture.",
                }
            ]
        },
        "/feed": stix,
        "/advisory": advisories,
        "/archive": {
            "snapshots": [
                {
                    "url": "http://synth-node-abc.test/notice-2021",
                    "captured_utc": "2021-04-10T00:00:00Z",
                    "title": "Legacy Contractor Notice DOC-2021-04 (Archived)",
                    "sha256": hashlib.sha256(b"DOC-2021-04 legacy contractor fixture").hexdigest(),
                }
            ]
        },
        "/blockchain": chain,
        "/evidence": {
            "artifacts": [
                {
                    "filename": "verified_advisory.txt",
                    "content_utf8": sample_doc.decode("utf-8"),
                    "sha256": hashlib.sha256(sample_doc).hexdigest(),
                }
            ]
        },
    }


def make_handler(payloads: dict[str, object]) -> type[BaseHTTPRequestHandler]:
    """Create isolated HTTP handler serving strictly local synthetic endpoints."""

    class RangeHandler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:  # noqa: N802
            parsed = urlparse(self.path)
            path = parsed.path.rstrip("/") or "/health"
            if path == "/search":
                qs = parse_qs(parsed.query)
                q = qs.get("q", [""])[0].lower()
                base = payloads["/search"]
                docs = base.get("documents", []) if isinstance(base, dict) else []
                hits = [d for d in docs if not q or q in json.dumps(d).lower()]
                body = json.dumps({"query": q, "hit_count": len(hits), "results": hits}, indent=2).encode("utf-8")
            elif path in payloads:
                body = json.dumps(payloads[path], indent=2).encode("utf-8")
            else:
                self.send_response(404)
                self.end_headers()
                self.wfile.write(b'{"error":"not_found"}')
                return
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, fmt: str, *args: object) -> None:
            return

    return RangeHandler


def main() -> int:
    parser = argparse.ArgumentParser(description="Run isolated 8-service Dark Web Cyber Range locally.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8780)
    args = parser.parse_args()
    srv = ThreadingHTTPServer((args.host, args.port), make_handler(build_service_payloads()))
    print(f"[OK] Dark Web Cyber Range serving 8 endpoints on http://{args.host}:{args.port}")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
