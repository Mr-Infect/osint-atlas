# Tool Guide: Gephi (Social Community & ForceAtlas2 Mode)

- **Official Documentation:** https://gephi.org/documentation/
- **License:** GPLv3 / CDDL | **Last Verified:** `2026-12-17`
- **Associated Module & Labs:** Module 06 (`06-05`, `06-10`), `LAB-06-01`

## 1. Purpose & Key Analytical Modules
Gephi renders large `GraphML`/`GEXF`/`CSV` exports visually, running **Modularity** (Blondel Louvain-style community detection) to partition nodes into color-coded subclusters and **ForceAtlas2** (Jacomy et al.) to separate dense internal clusters from peripheral isolates.

## 2. Analytical Best Practices & Limitations
1. **Always Import From Verified `osint-graph` GraphML**: Keep `edge_type` attributes (`repost` vs `reply`) distinct so you can run Gephi Filters (`Partition -> edge_type`) instead of conflating critics with amplifiers!
2. **Avoid "Hairball" Overplotting**: Set `Edge Weight >= 2` or inspect the Giant Connected Component cleanly before running ForceAtlas2; never use spatial screen proximity inside a ForceAtlas2 screenshot as "proof" of coordinated conspiracy.
3. **When NOT to use Gephi**: Never run reproducibility-critical quantitative reports manually by clicking Gephi buttons—compute deterministic metrics via `osint-graph` / NetworkX scripts and use Gephi strictly for visual validation.
