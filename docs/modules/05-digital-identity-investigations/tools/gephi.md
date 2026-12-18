# Tool Guide: Gephi (Entity Graph Visualization Mode)

- **Official Documentation:** https://gephi.org/documentation/
- **License:** GPLv3 / CDDL
- **Maintenance Status:** Actively maintained open-source desktop platform (`v0.10.x`, Last verified: `2026-12-17`)
- **Cross-Reference:** See [Module 06 Gephi Guide](../../06-social-media-intelligence/tools/gephi.md) for ForceAtlas2 layout physics, modularity tuning, and social graph metrics.
- **Associated Module & Labs:** Module 05 (`05-09`, `05-12`)

## 1. Purpose in Digital Identity Investigations
Gephi renders **GEXF / GraphML / CSV edge tables** exported from Python (`osint-resolve`, `osint-graph`, NetworkX) so analysts can visually inspect resolved clusters, color nodes by `source_domain` or `ground_truth_cluster`, size nodes by degree, and spot unexpected "bridge" collisions connecting distinct organizational clusters.

## 2. Investigative Hygiene & Limitations
- **Layout Aesthetics != Statistical Proof**: Force-directed layouts (ForceAtlas2, Fruchterman-Reingold) visually pull connected nodes close together—creating an **optical illusion of guilt by proximity** even when edges reflect weak weight (`0.52`). Always label/filter edge weights (`>= 0.75`) before exporting report screenshots!
- **RAM Budget on 4–8 GB Systems**: Gephi's JVM defaults should be capped cleanly for large graphs, or export filtered high-signal subgraphs (`< 5,000` nodes) from `sqlite3` / `osint-graph` first.
- **When NOT to use Gephi**: Never use Gephi as your data-cleaning or record-linkage engine; compute normalized comparisons, conflict penalties, and precision/recall scores deterministically in Python/SQLite first.
