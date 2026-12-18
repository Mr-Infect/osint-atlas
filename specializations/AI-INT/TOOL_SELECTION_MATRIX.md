# AI-INT Tool Selection Framework

See centralized catalog at [../TOOL_CATALOG.md](../TOOL_CATALOG.md).

| Ecosystem Tool | Purpose | License / Tier | Offline Alternative Inside `.venv` |
|---|---|---|---|
| `HybridRetriever` + `LexicalOverlapReranker` | Production Hybrid RRF + Cross-Score Stack | MIT / Local | CPU SQLite FTS5 + `LocalVectorStore` |
| `AtlasGraphRAG` & `AtlasMCPServer` | Candidate Quarantine & JSON-RPC 2.0 MCP | MIT / Local | Stdio / Loopback `127.0.0.1` |
| `osint-ai-bench` (`ATLAS-INTEL-BENCH`) | 300-Task Stratified Evaluation Suite | CC BY-SA / MIT | Offline deterministic + optional Ollama |
| `WorkbenchAIEngine` & `LocalAITraceLogger` | 14 AI Workbench Views & Trace Auditing | MIT / Local | Zero external telemetry default |
