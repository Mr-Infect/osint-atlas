# Tool Guide: MCP SDK & JSON-RPC 2.0 Server Implementation

- **Official Specification**: https://modelcontextprotocol.io/specification (Accessed `2026-12-18`).
- **OSINT-ATLAS Implementation**: [`AtlasMCPServer`](../../tools/osint_atlas/ai/mcp/server.py) (`osint-ai-mcp`) implements JSON-RPC 2.0 `initialize`, `ping`, `tools/list`, `tools/call`, `resources/list`, `resources/read`, `prompts/list`, and `prompts/get` over stdio and loopback HTTP.

## Essential Security Posture

1. **Scope Binding**: Server binds at startup to a single `active_case_id` and rejects resource URIs or tool calls targeting any other case.
2. **Read-Only Default**: Mutations require `read_only_mode=False` AND explicit `analyst_approved=True`.
3. **Structured Audit Logging**: Every MCP request and tool call appends JSONL trace records (`timestamp_utc`, `method`/`tool`, `ok`, `case_id`).
