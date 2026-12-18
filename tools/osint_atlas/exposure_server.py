"""Loopback-only HTTP server for local browser exposure and cookie tracking labs.

Binds strictly to 127.0.0.1 so students can inspect their own browser's HTTP headers,
Client Hints, timezone/Canvas/WebGL attributes, cookies, ETag caching, and localStorage
without transmitting any telemetry externally.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import sys
import uuid
from collections.abc import Sequence
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any

from osint_atlas.logging_utils import configure_logging


def render_exposure_html(headers: dict[str, str], client_addr: str) -> str:
    """Render an offline self-contained HTML page reflecting request headers locally."""
    rows = "".join(
        f"<tr><td><code>{html.escape(k)}</code></td><td><code>{html.escape(v)}</code></td></tr>"
        for k, v in sorted(headers.items())
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>OSINT-ATLAS Local Browser Exposure Lab</title>
  <style>
    body {{ font-family: sans-serif; margin: 2rem; background: #0f172a; color: #e2e8f0; }}
    table {{ border-collapse: collapse; width: 100%; margin-bottom: 1.5rem; }}
    th, td {{ border: 1px solid #334155; padding: 0.5rem; text-align: left; }}
    th {{ background: #1e293b; }}
    .note {{ padding: 0.75rem; border-left: 4px solid #38bdf8; background: #1e293b; }}
  </style>
</head>
<body>
  <h1>OSINT-ATLAS Local Exposure Inspector (127.0.0.1 Only)</h1>
  <p class="note">Loopback demonstration only. No data leaves your workstation.
  Client socket: <code>{html.escape(client_addr)}</code></p>
  <h2>1. Observed HTTP Request Headers</h2>
  <table><thead><tr><th>Header</th><th>Value</th></tr></thead><tbody>{rows}</tbody></table>
  <h2>2. Client-Side Fingerprint Surface (Evaluated Locally in Browser)</h2>
  <table><tbody id="js-surface"></tbody></table>
  <script>
    (function() {{
      const canvas = document.createElement('canvas');
      const ctx = canvas.getContext('2d');
      let canvasPreview = 'unavailable';
      if (ctx) {{
        ctx.font = '14px sans-serif';
        ctx.fillText('OSINT-ATLAS-FP-TEST', 2, 16);
        canvasPreview = canvas.toDataURL().slice(0, 64) + '...';
      }}
      const attrs = [
        ['navigator.userAgent', navigator.userAgent],
        ['navigator.language', navigator.language],
        ['navigator.platform', navigator.platform],
        ['navigator.hardwareConcurrency', String(navigator.hardwareConcurrency)],
        ['Timezone', Intl.DateTimeFormat().resolvedOptions().timeZone],
        ['Screen', window.screen.width + 'x' + window.screen.height],
        ['Canvas DataURL Prefix', canvasPreview]
      ];
      const tbody = document.getElementById('js-surface');
      for (const [k, v] of attrs) {{
        const tr = document.createElement('tr');
        const td1 = document.createElement('td'); td1.textContent = k;
        const td2 = document.createElement('td'); td2.textContent = v;
        tr.appendChild(td1); tr.appendChild(td2); tbody.appendChild(tr);
      }}
    }})();
  </script>
</body>
</html>
"""


def render_tracker_html(cookie_id: str, if_none_match: str, etag_val: str) -> str:
    """Render an offline synthetic cookie/localStorage/ETag tracking lab page."""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>OSINT-ATLAS Cookies &amp; Storage Lab</title>
  <style>
    body {{ font-family: sans-serif; margin: 2rem; background: #0f172a; color: #e2e8f0; }}
    code {{ background: #1e293b; padding: 0.15rem 0.35rem; border-radius: 4px; }}
  </style>
</head>
<body>
  <h1>Synthetic Tracking &amp; Storage Inspection (Localhost Only)</h1>
  <ul>
    <li>Observed Cookie Session ID: <code>{html.escape(cookie_id)}</code></li>
    <li>Assigned / Echoed ETag: <code>{html.escape(etag_val)}</code>
    (Client sent If-None-Match: <code>{html.escape(if_none_match or "none")}</code>)</li>
    <li>localStorage key <code>atlas_synthetic_uid</code>: <code id="ls-val">checking...</code></li>
  </ul>
  <script>
    let uid = localStorage.getItem('atlas_synthetic_uid');
    if (!uid) {{
      uid = 'ls-' + Math.random().toString(16).slice(2, 10);
      localStorage.setItem('atlas_synthetic_uid', uid);
    }}
    sessionStorage.setItem('atlas_tab_marker', 'active');
    document.getElementById('ls-val').textContent = uid;
  </script>
</body>
</html>
"""


class ExposureHandler(BaseHTTPRequestHandler):
    """HTTP request handler serving strictly loopback educational endpoints."""

    def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
        return

    def do_GET(self) -> None:  # noqa: N802
        headers_dict = {k: v for k, v in self.headers.items()}
        if self.path == "/api/headers":
            payload = {
                "client_ip": self.client_address[0],
                "headers": headers_dict,
            }
            body = json.dumps(payload, indent=2).encode("utf-8")
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        if self.path.startswith("/tracker"):
            cookie_hdr = self.headers.get("Cookie", "")
            session_id = ""
            for part in cookie_hdr.split(";"):
                part = part.strip()
                if part.startswith("atlas_sid="):
                    session_id = part.split("=", 1)[1]
            is_new = not bool(session_id)
            if is_new:
                session_id = f"syn-{uuid.uuid4().hex[:12]}"
            if_none_match = self.headers.get("If-None-Match", "")
            etag_val = (
                if_none_match or f'"etag-{hashlib.sha256(session_id.encode()).hexdigest()[:10]}"'
            )

            body = render_tracker_html(session_id, if_none_match, etag_val).encode("utf-8")
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("ETag", etag_val)
            self.send_header("Cache-Control", "private, max-age=300")
            if is_new:
                self.send_header(
                    "Set-Cookie",
                    f"atlas_sid={session_id}; Path=/; HttpOnly; SameSite=Lax",
                )
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        body = render_exposure_html(headers_dict, self.client_address[0]).encode("utf-8")
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Accept-CH", "Sec-CH-UA-Platform, Sec-CH-UA-Arch")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def create_server(port: int = 8765) -> ThreadingHTTPServer:
    """Create a loopback-only HTTP server on 127.0.0.1."""
    return ThreadingHTTPServer(("127.0.0.1", port), ExposureHandler)


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-exposure-server."""
    parser = argparse.ArgumentParser(
        prog="osint-exposure-server",
        description="Start a 127.0.0.1-only browser exposure & cookie inspection server.",
    )
    parser.add_argument("--port", type=int, default=8765, help="Loopback TCP port (default: 8765)")
    parser.add_argument(
        "--log-level",
        default="INFO",
        choices=("DEBUG", "INFO", "WARNING", "ERROR"),
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-exposure-server."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level)
    if not (1 <= args.port <= 65535):
        logger.error("Port must be between 1 and 65535.")
        return 1

    server = create_server(args.port)
    actual_port = server.server_address[1]
    print(f"Serving local exposure lab on http://127.0.0.1:{actual_port}/ (Ctrl+C to stop)")
    print(f"Tracking & storage lab URL: http://127.0.0.1:{actual_port}/tracker")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down local exposure server.")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
