# Tool Guide: NetworkX (Entity Linkage Graph Mode)

- **Official Documentation:** https://networkx.org/documentation/
- **License:** BSD 3-Clause License
- **Maintenance Status:** Actively maintained (Last verified: `2026-12-17`)
- **Cross-Reference:** See also Module 06's dedicated social-centrality guide (`06-social-media-intelligence/tools/networkx.md`) for full PageRank, modularity, and betweenness workflows.
- **Associated Module & Labs:** Module 05 (`05-07`, `05-09`, `05-12`), `LAB-05-01`, `LAB-05-02`

## 1. Purpose in Digital Identity Resolution
While `osint-resolve` computes pairwise similarity scores and conflict penalties, representing resolved candidate links as a graph ($G = (V, E)$, nodes = records/selectors, weighted edges = composite linkage score) lets investigators spot **connected components**, **transitive contradiction bridges**, and **bipartite identity-to-selector hubs** cleanly!

## 2. Detecting Transitive Collisions in Python (`Local processing`)
```python
# Standard NetworkX pattern alongside osint-resolve JSON output:
# import json, networkx as nx
# data = json.loads(open("/tmp/m05-links.json").read())
# G = nx.Graph()
# for edge in data["links"]:
#     G.add_edge(edge["left_id"], edge["right_id"], weight=edge["score"])
# for comp in nx.connected_components(G):
#     if len(comp) > 4:
#         print("Review dense/chained component:", comp)
```
- **Why inspect `nx.connected_components`?** Any bridge record joining two otherwise non-overlapping org/domain subclusters appears immediately as an articulation point (`nx.articulation_points(G)`), signaling a likely false-positive collision hub!

## 3. Limitations & When NOT to Use NetworkX
- **Memory Scaling**: Pure-Python dicts/graphs in NetworkX fit roughly `10^4`–`10^5` nodes comfortably on 4–8 GB laptops; above ~500k dense edges, pre-filter/block in SQLite or DuckDB first (`sqlite-record-linkage.md`).
- **When NOT to use**: Do not draw large raw hairballs (`10,000` unblocked nodes) expecting visual insight—use `osint-resolve` threshold filtering first, or hand off GraphML to **Gephi** (`gephi.md`).
