"""ATLAS Intelligence MCP Server exports.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from osint_atlas.ai.mcp.server import (
    MCP_PROTOCOL_VERSION,
    AtlasMCPServer,
    run_mcp_localhost_http,
)

__all__ = ["AtlasMCPServer", "MCP_PROTOCOL_VERSION", "run_mcp_localhost_http"]
