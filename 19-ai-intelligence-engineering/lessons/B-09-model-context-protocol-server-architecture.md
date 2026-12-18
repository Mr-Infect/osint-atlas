# Lesson B-09: Model Context Protocol (MCP) Server Architecture

**Module**: `19-ai-intelligence-engineering` | **Track**: Advanced Supplementary Specialization (`SUPP-AI-B`)  
**Code Implementation**: [`AtlasMCPServer`](../../tools/osint_atlas/ai/mcp/server.py)

![ATLAS MCP JSON-RPC Isolation](../assets/mcp-jsonrpc-isolation.svg)

## 1. Purpose & Protocol Architecture

The **Model Context Protocol (MCP)** standardizes how AI clients discover and call external tools, read structured evidence resources, and fetch versioned prompt templates over JSON-RPC 2.0 (`stdio` or local HTTP). Rather than wiring bespoke glue code for every client model, OSINT-ATLAS exposes one hardened server (`osint-ai-mcp`) wrapping `IntelligenceToolRegistry`.

## 2. Supported JSON-RPC 2.0 Methods

- `initialize`: Negotiates `protocolVersion` (`2024-11-05`), server metadata, active `activeCaseScope`, and `readOnlyDefault`.
- `ping`: Health liveness check.
- `tools/list` / `tools/call`: Enumerates the 12 typed intelligence tools and dispatches arguments under case-scope checks.
- `resources/list` / `resources/read`: Exposes strictly scoped evidence URIs formatted as `atlas://case/{case_id}/evidence/{evidence_id}`. Any cross-case URI or path traversal attempt is rejected with JSON-RPC error `-32602`.
- `prompts/list` / `prompts/get`: Serves versioned prompt templates cleanly.

## 3. Defense-in-Depth Security Controls

1. **Startup Case Lock**: `AtlasMCPServer` requires an explicit `active_case_id` at initialization; clients cannot switch cases mid-session.
2. **Read-Only Default (`read_only_mode=True`)**: Even if a client sends `analyst_approved=true`, read-only server mode blocks mutating calls until an authorized local analyst session turns on write approval explicitly.
3. **Immutable Audit Trail**: Every request and tool execution records a timestamped JSONL entry (`audit_log_path`) supporting post-investigation forensic auditing.
4. **Loopback Binding Only**: `run_mcp_localhost_http` rejects non-loopback interfaces (`0.0.0.0`) cleanly.

## 4. Authoritative References

1. Model Context Protocol Specification & Security Best Practices. https://modelcontextprotocol.io/specification (Accessed 2026-12-18).
2. JSON-RPC 2.0 Specification. https://www.jsonrpc.org/specification (Accessed 2026-12-18).
