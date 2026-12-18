"""Local 127.0.0.1 simulated corporate portal & paginated API for Phase 3 Mini-Capstone."""

from __future__ import annotations

import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

CAP_RECORDS = [
    {
        "filing_id": "KMA-2022-041",
        "entity": "Kestrel Meridian Audit",
        "domain": "kestrel-audit.example",
        "status": "SUSPENDED_ADMIN_HOLD",
        "effective_utc": "2022-05-10T00:00:00Z",
        "notes": "Temporary clerical filing delay; superseded in 2023.",
    },
    {
        "filing_id": "KMA-2023-009",
        "entity": "Kestrel Meridian Audit",
        "domain": "kestrel-audit.example",
        "status": "REINSTATED",
        "effective_utc": "2023-02-14T00:00:00Z",
        "notes": "Hold cleared and compliance restored.",
    },
    {
        "filing_id": "KMA-2026-112",
        "entity": "Kestrel Meridian Audit",
        "domain": "kestrel-audit.example",
        "status": "ACTIVE_COMPLIANT",
        "effective_utc": "2026-11-01T00:00:00Z",
        "notes": "Current active registry standing.",
    },
    {
        "filing_id": "RDAP-ALERT-901",
        "entity": "tender-kestrel-audit.example",
        "domain": "tender-kestrel-audit.example",
        "status": "UNVERIFIED_LOOKALIKE",
        "effective_utc": "2026-12-12T00:00:00Z",
        "notes": "Newly registered lookalike domain (4 days old); not owned by Kestrel Meridian Audit.",
    },
]

HTML_ORG = """<!doctype html>
<html>
<head>
  <meta charset="utf-8"/>
  <title>Kestrel Meridian Audit — Official Directory</title>
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "Organization",
    "name": "Kestrel Meridian Audit",
    "url": "https://kestrel-audit.example",
    "sameAs": ["https://code.example/e_lindqvist_kma"],
    "contactPoint": {"@type": "ContactPoint", "email": "elena.lindqvist@kestrel-audit.example"}
  }
  </script>
</head>
<body>
  <h1>Kestrel Meridian Audit</h1>
  <p>Primary Partner: <a href="mailto:elena.lindqvist@kestrel-audit.example">Elena Lindqvist</a></p>
  <p>Authorized Code Forge Profile: <a href="https://code.example/e_lindqvist_kma">e_lindqvist_kma</a></p>
  <p>Warning: Domains ending in <code>tender-kestrel-audit.example</code> are unauthorized lookalikes.</p>
</body>
</html>
"""


def create_capstone_server(port: int = 0) -> ThreadingHTTPServer:
    """Create local loopback capstone server with 429 simulation + bearer auth."""
    state = {"retried": False}

    class _Handler(BaseHTTPRequestHandler):
        def log_message(self, format: str, *args: object) -> None:
            return

        def do_GET(self) -> None:  # noqa: N802
            parsed = urlparse(self.path)
            if parsed.path == "/org":
                body = HTML_ORG.encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
                return

            if parsed.path == "/api/v1/corporate-records":
                auth = self.headers.get("Authorization", "")
                if auth != "Bearer cap-p3-token":
                    err = json.dumps({"error": "unauthorized"}).encode("utf-8")
                    self.send_response(401)
                    self.send_header("Content-Type", "application/json")
                    self.send_header("Content-Length", str(len(err)))
                    self.end_headers()
                    self.wfile.write(err)
                    return

                if not state["retried"]:
                    state["retried"] = True
                    msg = json.dumps({"error": "rate_limited"}).encode("utf-8")
                    self.send_response(429)
                    self.send_header("Retry-After", "0")
                    self.send_header("Content-Type", "application/json")
                    self.send_header("Content-Length", str(len(msg)))
                    self.end_headers()
                    self.wfile.write(msg)
                    return

                qs = parse_qs(parsed.query)
                cursor = int(qs.get("cursor", ["0"])[0])
                limit = int(qs.get("limit", ["2"])[0])
                chunk = CAP_RECORDS[cursor : cursor + limit]
                next_cur = str(cursor + limit) if cursor + limit < len(CAP_RECORDS) else None
                payload = json.dumps({"records": chunk, "next_cursor": next_cur}).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)
                return

            self.send_response(404)
            self.end_headers()

    return ThreadingHTTPServer(("127.0.0.1", port), _Handler)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Run local Phase 3 Capstone server.")
    p.add_argument("--port", type=int, default=8765)
    args = p.parse_args()
    srv = create_capstone_server(args.port)
    print(f"Serving capstone HTTP fixture on http://127.0.0.1:{srv.server_address[1]}")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()
