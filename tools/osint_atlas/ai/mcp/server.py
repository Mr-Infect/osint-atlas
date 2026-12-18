"""ATLAS Intelligence MCP Server (JSON-RPC 2.0 over stdio or localhost HTTP).

Implements Model Context Protocol server primitives (`initialize`, `ping`,
`tools/list`, `tools/call`, `resources/list`, `resources/read`, `prompts/list`,
`prompts/get`) strictly bounded to an active `case_id`, read-only by default,
with structured JSONL audit logging and zero arbitrary shell/URL execution.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from typing import IO, Any

from osint_atlas.ai.prompts.library import DEFAULT_PROMPTS
from osint_atlas.ai.tools.registry import IntelligenceToolRegistry

MCP_PROTOCOL_VERSION = "2024-11-05"


class AtlasMCPServer:
    """Case-isolated JSON-RPC 2.0 MCP server for intelligence tools & resources."""

    def __init__(
        self,
        registry: IntelligenceToolRegistry,
        *,
        active_case_id: str,
        read_only_mode: bool = True,
        audit_log_path: Path | None = None,
    ) -> None:
        if not active_case_id.strip():
            raise ValueError("active_case_id is mandatory for MCP server isolation")
        self.registry = registry
        self.active_case_id = active_case_id
        self.read_only_mode = read_only_mode
        self.audit_log_path = audit_log_path
        self.audit_events: list[dict[str, Any]] = []

    def handle_request(self, request: dict[str, Any]) -> dict[str, Any]:
        """Process one JSON-RPC 2.0 request object and return structured JSON-RPC response."""
        req_id = request.get("id")
        method = str(request.get("method", ""))
        params = request.get("params") or {}
        if request.get("jsonrpc") != "2.0" or not method:
            return self._error(req_id, -32600, "Invalid JSON-RPC 2.0 Request")

        self._record_audit("MCP_REQUEST", {"method": method, "case_id": self.active_case_id})

        if method == "initialize":
            return self._ok(
                req_id,
                {
                    "protocolVersion": MCP_PROTOCOL_VERSION,
                    "serverInfo": {"name": "osint-atlas-mcp", "version": "0.1.0"},
                    "capabilities": {
                        "tools": {"listChanged": False},
                        "resources": {"subscribe": False},
                        "prompts": {"listChanged": False},
                    },
                    "activeCaseScope": self.active_case_id,
                    "readOnlyDefault": self.read_only_mode,
                },
            )

        if method == "ping":
            return self._ok(req_id, {})

        if method == "tools/list":
            tools = [
                {
                    "name": t.name,
                    "description": t.description,
                    "inputSchema": t.input_schema,
                    "annotations": {
                        "readOnlyHint": t.read_only,
                        "requiresApproval": t.requires_approval,
                    },
                }
                for t in self.registry.list_tools()
            ]
            return self._ok(req_id, {"tools": tools})

        if method == "tools/call":
            tool_name = str(params.get("name", ""))
            args = dict(params.get("arguments") or {})
            approved = bool(params.get("analyst_approved", False)) and not self.read_only_mode
            res = self.registry.call_tool(
                tool_name,
                args,
                active_case_id=self.active_case_id,
                analyst_approved=approved,
            )
            self._record_audit(
                "MCP_TOOL_CALL",
                {"tool": tool_name, "ok": res.ok, "case_id": self.active_case_id},
            )
            return self._ok(
                req_id,
                {
                    "isError": not res.ok,
                    "content": [{"type": "text", "text": json.dumps(res.data, indent=2)}],
                    "structuredContent": res.data,
                },
            )

        if method == "resources/list":
            with self.registry.db.connect() as conn:
                evs = conn.execute(
                    "SELECT evidence_id, source_id FROM evidence_objects WHERE case_id = ?",
                    (self.active_case_id,),
                ).fetchall()
            resources = [
                {
                    "uri": f"atlas://case/{self.active_case_id}/evidence/{r['evidence_id']}",
                    "name": str(r["evidence_id"]),
                    "mimeType": "application/json",
                }
                for r in evs
            ]
            return self._ok(req_id, {"resources": resources})

        if method == "resources/read":
            uri = str(params.get("uri", ""))
            prefix = f"atlas://case/{self.active_case_id}/evidence/"
            if not uri.startswith(prefix):
                return self._error(
                    req_id,
                    -32602,
                    f"Resource URI outside active case scope '{self.active_case_id}': {uri}",
                )
            ev_id = uri[len(prefix) :]
            ev = self.registry.adapter.get_evidence(ev_id)
            if not ev or ev.get("case_id") != self.active_case_id:
                return self._error(req_id, -32004, f"Unknown resource: {uri}")
            return self._ok(
                req_id,
                {
                    "contents": [
                        {
                            "uri": uri,
                            "mimeType": "application/json",
                            "text": json.dumps(ev, indent=2),
                        }
                    ]
                },
            )

        if method == "prompts/list":
            return self._ok(
                req_id,
                {
                    "prompts": [
                        {"name": p.name, "description": p.task_instruction, "version": p.version}
                        for p in DEFAULT_PROMPTS.values()
                    ]
                },
            )

        if method == "prompts/get":
            pname = str(params.get("name", ""))
            if pname not in DEFAULT_PROMPTS:
                return self._error(req_id, -32602, f"Unknown prompt '{pname}'")
            p = DEFAULT_PROMPTS[pname]
            return self._ok(
                req_id,
                {
                    "description": p.task_instruction,
                    "messages": [
                        {
                            "role": "system",
                            "content": {"type": "text", "text": p.system_instruction},
                        }
                    ],
                },
            )

        return self._error(req_id, -32601, f"Method not found: {method}")

    def serve_stdio(self, stdin: IO[str] | None = None, stdout: IO[str] | None = None) -> int:
        """Process line-delimited JSON-RPC 2.0 messages cleanly over stdio."""
        inp = stdin or sys.stdin
        out = stdout or sys.stdout
        for line in inp:
            stripped = line.strip()
            if not stripped:
                continue
            try:
                req = json.loads(stripped)
            except json.JSONDecodeError as exc:
                resp = self._error(None, -32700, f"Parse error: {exc}")
            else:
                resp = self.handle_request(req)
            out.write(json.dumps(resp) + "\n")
            out.flush()
        return 0

    def _record_audit(self, action: str, details: dict[str, Any]) -> None:
        entry = {
            "timestamp_utc": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
            "action": action,
            "details": details,
        }
        self.audit_events.append(entry)
        if self.audit_log_path is not None:
            self.audit_log_path.parent.mkdir(parents=True, exist_ok=True)
            with self.audit_log_path.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps(entry) + "\n")

    @staticmethod
    def _ok(req_id: Any, result: dict[str, Any]) -> dict[str, Any]:
        return {"jsonrpc": "2.0", "id": req_id, "result": result}

    @staticmethod
    def _error(req_id: Any, code: int, message: str) -> dict[str, Any]:
        return {"jsonrpc": "2.0", "id": req_id, "error": {"code": code, "message": message}}


def run_mcp_localhost_http(
    server: AtlasMCPServer,
    *,
    host: str = "127.0.0.1",
    port: int = 8765,
) -> HTTPServer:
    """Create bounded localhost-only JSON-RPC HTTP endpoint for inspection labs."""
    if host not in {"127.0.0.1", "localhost", "::1"}:
        raise ValueError("MCP HTTP server restricted to loopback interfaces only")

    class _Handler(BaseHTTPRequestHandler):
        def do_POST(self) -> None:
            length = min(int(self.headers.get("Content-Length", "0")), 1_048_576)
            raw = self.rfile.read(length)
            try:
                req = json.loads(raw.decode("utf-8"))
                resp = server.handle_request(req)
                code = 200
            except Exception as exc:
                resp = {
                    "jsonrpc": "2.0",
                    "id": None,
                    "error": {"code": -32700, "message": str(exc)},
                }
                code = 400
            body = json.dumps(resp).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, format: str, *args: object) -> None:
            del format, args

    return HTTPServer((host, port), _Handler)
