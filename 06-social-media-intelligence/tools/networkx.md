# Tool Guide: NetworkX (Social Graph Centrality & Community Mode)

- **Official Documentation:** https://networkx.org/documentation/
- **License:** BSD 3-Clause License | **Last Verified:** `2026-12-17`
- **Cross-Reference:** See [Module 05 NetworkX Guide](../../05-digital-identity-investigations/tools/networkx.md) for entity-resolution component auditing.
- **Associated Module & Labs:** Module 06 (`06-04`, `06-05`), `LAB-06-01`, `LAB-06-04`

## 1. Purpose & Core SOCMINT Workflow
NetworkX computes exact structural metrics (`in_degree_centrality`, `betweenness_centrality`, `pagerank`, `greedy_modularity_communities`) on directed (`nx.DiGraph`), undirected (`nx.Graph`), and typed multigraph (`nx.MultiDiGraph`) interaction networks, with native `.graphml` export for Gephi/Cytoscape.

## 2. Example Usage vs. `osint-graph` (`Local processing`)
```python
# NetworkX pattern corresponding directly to OSINT-ATLAS's stdlib osint-graph CLI:
# import json, networkx as nx
# edges = json.loads(open("06-social-media-intelligence/datasets/synthetic-social-small/edges.json").read())
# G = nx.DiGraph()
# for e in edges:
#     G.add_edge(e["src_account"], e["dst_account"], edge_type=e["edge_type"])
# pr = nx.pagerank(G, alpha=0.85)
# btw = nx.betweenness_centrality(G)  # Ulrik Brandes O(|V||E|) exact algorithm
```

## 3. Common Mistakes & When NOT to Use NetworkX
- **Weighted Shortest Paths Trap**: `nx.betweenness_centrality(G, weight="weight")` interprets `weight` as *distance cost*! If `weight = repost_count` (stronger tie = closer!), larger counts make nodes look *farther apart* unless you invert (`dist = 1.0 / weight`).
- **Directionality Neglect**: Running `betweenness_centrality` blindly on an un-collapsed undirected graph hides asymmetric broadcaster (`k_out`) vs authority (`k_in`) roles.
- **When NOT to use**: Graphs exceeding ~500k edges on 4–8 GB RAM systems—filter or pre-aggregate edge weights in `DuckDB` / `SQLite` first!
