"""Loopback-only simulated HTTP, REST API, and dynamic JS site server for Module 04 labs.

Binds strictly to 127.0.0.1 and serves:
- /legacy-notice -> 302 redirect to /api/v1/records
- /api/v1/records -> cursor-paginated JSON, simulated 429 rate limit, Bearer auth option
- /dynamic -> JavaScript-rendered HTML page fetching /api/dynamic-records
- /org -> static HTML organization table for LAB-04-06

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import json
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any
from urllib.parse import parse_qs, urlparse

SYNTHETIC_RECORDS = [
    {
        "id": "ENT-001",
        "name": "Northwind Civic Transit",
        "status": "Active",
        "updated": "2026-10-01T08:00:00Z",
    },
    {
        "id": "ENT-002",
        "name": "Harborlight Logistics",
        "status": "Active",
        "updated": "2026-10-15T12:00:00Z",
    },
    {
        "id": "ENT-003",
        "name": "Cedar Systems Ltd",
        "status": "Active",
        "updated": "2026-11-02T09:30:00Z",
    },
    {
        "id": "ENT-004",
        "name": "Meridian BioSupply",
        "status": "Review",
        "updated": "2026-11-20T14:15:00Z",
    },
]

DYNAMIC_HTML = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Dynamic Registry Portal</title></head>
<body>
  <h1>Dynamic Registry Portal (JS Rendered)</h1>
  <div id="status">Loading...</div>
  <table id="dyn-table"><tbody></tbody></table>
  <script>
    fetch('/api/dynamic-records').then(r => r.json()).then(data => {
      document.getElementById('status').textContent = 'Loaded';
      const tbody = document.querySelector('#dyn-table tbody');
      for (const item of data.items) {
        const tr = document.createElement('tr');
        tr.innerHTML = '<td>' + item.id + '</td><td>' + item.name + '</td>';
        tbody.appendChild(tr);
      }
    });
  </script>
</body></html>
"""

ORG_HTML = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Northwind Public Filings</title></head>
<body>
  <h1>Northwind Public Filings</h1>
  <table id="filings">
    <tr><th>entity_id</th><th>name</th><th>status</th></tr>
    <tr><td>ENT-099</td><td>Northwind Municipal Depot</td><td>Active</td></tr>
  </table>
</body></html>
"""


class LabHttpHandler(BaseHTTPRequestHandler):
    """Loopback handler for Module 04 HTTP, API, and dynamic rendering labs."""

    rate_limit_hits: int = 0
    require_token: str | None = None
    simulate_429_once: bool = False

    def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
        return

    def _send_json(
        self, code: HTTPStatus, payload: dict[str, Any], extra: dict[str, str] | None = None
    ) -> None:
        body = json.dumps(payload, indent=2).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("X-Atlas-Lab", "module-04")
        if extra:
            for k, v in extra.items():
                self.send_header(k, v)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        qs = parse_qs(parsed.query)

        if parsed.path == "/legacy-notice":
            self.send_response(HTTPStatus.FOUND)
            self.send_header("Location", "/api/v1/records")
            self.send_header("Content-Length", "0")
            self.end_headers()
            return

        if parsed.path == "/api/v1/records":
            if (
                self.require_token
                and self.headers.get("Authorization") != f"Bearer {self.require_token}"
            ):
                self._send_json(
                    HTTPStatus.UNAUTHORIZED, {"error": "Missing or invalid Bearer token"}
                )
                return
            if self.simulate_429_once and type(self).rate_limit_hits == 0:
                type(self).rate_limit_hits += 1
                self._send_json(
                    HTTPStatus.TOO_MANY_REQUESTS,
                    {"error": "Rate limit exceeded"},
                    extra={"Retry-After": "0"},
                )
                return

            cursor = int(qs.get("cursor", ["0"])[0])
            limit = int(qs.get("limit", ["2"])[0])
            slice_recs = SYNTHETIC_RECORDS[cursor : cursor + limit]
            next_c = str(cursor + limit) if (cursor + limit) < len(SYNTHETIC_RECORDS) else None
            self._send_json(
                HTTPStatus.OK,
                {"api_version": "v1", "records": slice_recs, "next_cursor": next_c},
            )
            return

        if parsed.path == "/api/dynamic-records":
            self._send_json(HTTPStatus.OK, {"items": SYNTHETIC_RECORDS[:2]})
            return

        if parsed.path == "/dynamic":
            body = DYNAMIC_HTML.encode("utf-8")
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        if parsed.path == "/org":
            body = ORG_HTML.encode("utf-8")
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        self._send_json(HTTPStatus.NOT_FOUND, {"error": "Endpoint not found"})


def create_lab_server(
    port: int = 0,
    require_token: str | None = None,
    simulate_429_once: bool = False,
) -> ThreadingHTTPServer:
    """Instantiate a loopback-only test HTTP/API server with configurable auth/429 behavior."""

    class ConfiguredHandler(LabHttpHandler):
        pass

    ConfiguredHandler.rate_limit_hits = 0
    ConfiguredHandler.require_token = require_token
    ConfiguredHandler.simulate_429_once = simulate_429_once
    return ThreadingHTTPServer(("127.0.0.1", port), ConfiguredHandler)
