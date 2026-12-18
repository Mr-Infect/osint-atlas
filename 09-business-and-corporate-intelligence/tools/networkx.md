# Tool Guide: `NetworkX` (Corporate Equity Traversal)

*Extends [Module 06 NetworkX Guide](../../06-social-media-intelligence/tools/networkx.md) for directed equity DAGs and cycles.*

- **Official Documentation**: [NetworkX Docs](https://networkx.org/documentation/stable/) | **License**: BSD-3-Clause | **Verified**: `2026-12-17`
- **Interaction Tier**: `Local processing` (pure-Python `osint-corp-graph` runs with zero external dependencies and exports `.graphml`!).

## Analytical Pattern
Represent holdings as a `DiGraph` (`edge["weight"] = equity_pct / 100.0`). Enumerate `nx.all_simple_paths(G, person, target)` cleanly to sum indirect paths while `nx.simple_cycles(G)` detects cross-shareholding loops safely (`09-04`).
