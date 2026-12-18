# Tool Guide: Cytoscape

- **Official Documentation:** https://cytoscape.org/
- **License:** LGPLv2.1 (Cytoscape Desktop) / MIT (Cytoscape.js) | **Last Verified:** `2026-12-17`
- **Associated Module & Labs:** Module 06 (`06-04`, `06-05`)

## 1. Purpose & Differentiators vs. Gephi
Originally built for molecular interaction networks, **Cytoscape** excels at **rule-based attribute styling** ("color nodes by `created_cohort`, draw edge arrows differently for `repost` vs `reply`, map thickness to `burst_overlap`") across small-to-medium (`< 50,000` edges) GraphML files exported from `osint-graph`.

## 2. When to Prefer Cytoscape Over Gephi—and Limitations
- Prefer Cytoscape when rich **tabular filtering and multi-edge-type visual mapping** matter more than continuous ForceAtlas2 physics on huge graphs.
- Like Gephi, runs on JVM memory budgets (`4–8 GB` student systems should filter down to top-degree or top-component subgraphs before importing).
