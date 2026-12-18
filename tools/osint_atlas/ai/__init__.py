"""OSINT-ATLAS Phase 7 AI Intelligence Engineering package.

Provides deterministic offline-first AI engineering components, optional local
inference adapters (Ollama / OpenAI-compatible localhost servers), hybrid
retrieval, GraphRAG atop Phase 6 `intel_graph.py`, typed tool calling,
JSON-RPC 2.0 MCP server, bounded multi-agent state machine, security guards,
hallucination/citation validation, and ATLAS-INTEL-BENCH evaluation.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

__all__ = [
    "agents",
    "chunking",
    "embeddings",
    "evaluation",
    "extraction",
    "graphrag",
    "ingestion",
    "mcp",
    "observability",
    "orchestration",
    "prompts",
    "providers",
    "reranking",
    "retrieval",
    "security",
    "tools",
    "validation",
]
