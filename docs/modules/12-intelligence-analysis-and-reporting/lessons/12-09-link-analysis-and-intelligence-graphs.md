# Chapter 12-09: Link Analysis and Provenance Knowledge Graphs

- **Alignment**: `GOSI-OBJ-05` | **Execution Mode**: `Local processing` (pure-Python stdlib analytical engines)

![Architecture Diagram](../assets/graph-traversal-bfs-dfs.svg)



Typing entities (`Organization`, `Domain`, `Certificate`, `Campaign`, `Indicator`, `Event`, `Report`) into bipartite and directed knowledge graphs reveals cross-domain pivots invisibly hidden in flat spreadsheets. Key topology metrics (`osint-intel-graph`):
- **Connected Components & BFS Shortest Path**: Reveals indirect paths (`Org A -> Registrar -> Shared MX -> Domain B`).
- **Degree Centrality**: Immediate edge count.
- **Brandes Betweenness Centrality**: Fraction of all shortest paths crossing a brokerage node.
- **Closeness & PageRank**: Global network proximity and recursive importance.

### Critical Non-Attribution Guardrail
Every edge inside `osint-intel-graph` REQUIRES a non-empty `evidence_ref`. Furthermore, **high centrality NEVER proves guilt or operational control**—commercial registrars, CDN edge proxies, and DNS providers naturally dominate shortest paths cleanly! Export GraphML cleanly with `--graphml` for Gephi/Neo4j CE.

## Authoritative References
- [Module 12 Sources](../references/SOURCES.md)
