# Tool Guide: `NetworkX` (Infrastructure Attribution Graphs)

*Extends [Module 06 `NetworkX` Guide](../../06-social-media-intelligence/tools/networkx.md) for heterogeneous infrastructure graphs.*

- **Official Documentation**: [NetworkX Bipartite & Graph Docs](https://networkx.org/documentation/stable/) | **License**: BSD-3-Clause | **Verified**: `2026-12-17`
- **Interaction Tier**: `Local processing` (Pure-Python core alternative in `.venv/bin/osint-infra-graph` requires zero extra wheels while exporting `GraphML` compatible with NetworkX/Gephi!).

## Module 08 Graph Modeling Rules
Model infrastructure graphs as typed heterogeneous graphs (`Domain`, `IP`, `Prefix`, `ASN`, `CertSerial`, `Registrar`) where edges carry `observed_from` / `observed_to` UTC windows and `weight`:
- Identify **high-degree vendor supernodes** (`shared_cdn: true` or `san_domains > threshold`) and isolate them before computing component connectivity so unrelated websites never collapse into fake threat clusters (`08-17`, `LAB-08-08`).
