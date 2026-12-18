# Lesson 06-05: Network Centrality and Community Analysis

**Lesson ID:** `06-05` | **Estimated Duration:** 90 minutes | **Prerequisites:** `06-04`

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Compute **Degree**, **Betweenness**, **Closeness**, **Eigenvector**, and **PageRank** centrality manually on a 5-node bowtie/bridge graph and explain when each metric diverges.
2. Explain **community detection** (Louvain / greedy modularity $Q$ & label propagation) and interpret cluster modularity honestly.
3. Articulate **why high centrality does NOT prove leadership, influence, or malicious coordination** ("Top Centrality Fallacy").

---

## 1. Five Centrality Lenses — Manually Worked Example

Consider a 5-node undirected network shaped like two triangles/clusters linked through a single **Bridge `B`**:
Edges: `(u1, A), (u2, A), (u1, u2), (A, B), (B, C)`. (`V = {u1, u2, A, B, C}`, $n = 5$).

```
    u1 ---- A ---- B ---- C
     \     /
      `u2-'
```

1. **Normalized Degree Centrality** $C_D(v) = \frac{\deg(v)}{n - 1}$:
   - $\deg(A) = 3 \implies C_D(A) = 3/4 = 0.75$ (local cluster hub!)
   - $\deg(B) = 2 \implies C_D(B) = 2/4 = 0.50$
   - $\deg(C) = 1 \implies C_D(C) = 1/4 = 0.25$

2. **Closeness Centrality** $C_C(v) = \frac{n - 1}{\sum_{w \ne v} d(v, w)}$:
   - From `A`: $d(A, u1)=1, d(A, u2)=1, d(A, B)=1, d(A, C)=2 \implies \sum d = 5 \implies C_C(A) = 4/5 = \mathbf{0.800}$.
   - From `B`: $d(B, A)=1, d(B, C)=1, d(B, u1)=2, d(B, u2)=2 \implies \sum d = 6 \implies C_C(B) = 4/6 = 0.667$.
   *(Watchout: if any node is unreachable (`d = inf`), standard closeness collapses unless computed per component or using harmonic mean $\sum \frac{1}{d}$!)*

3. **Unnormalized Betweenness Centrality** $C_B(v) = \sum_{s < t} \frac{\sigma_{st}(v)}{\sigma_{st}}$ (across the $\binom{4}{2} = 6$ pairs excluding $v$):
   - **Check `B`**: `B` lies on **every** shortest path connecting `{u1, u2, A}` to `C`: `(u1, C)`, `(u2, C)`, `(A, C)` $\implies C_B(B) = \mathbf{3.0}$.
   - **Check `A`**: `A` lies on every shortest path from `{u1, u2}` to `{B, C}`: `(u1, B)`, `(u1, C)`, `(u2, B)`, `(u2, C)` $\implies C_B(A) = \mathbf{4.0}$!
   - **Check `u1`**, `u2`, `C`: zero shortest paths pass through them $\implies C_B = \mathbf{0.0}$.
   *(Notice how `Bridge B` has `0.50` degree yet high betweenness; in symmetric two-triangle graphs, the central connector has `deg=2` yet beats degree-3 hubs in betweenness!)*

4. **Eigenvector Centrality & PageRank ($\alpha = 0.85$)**:
   - **Eigenvector Centrality**: Score proportional to sum of neighbors' scores ($\mathbf{x} = \frac{1}{\lambda_{\max}} M \mathbf{x}$). **Failure mode in directed acyclic graphs (DAGs)**: any node with zero in-edges (`u` never reposted by others) gets score **0**, even if downstream trees depend on it!
   - **PageRank**: Adds uniform teleport probability $\frac{1 - \alpha}{n}$ and divides outbound vote by $k_{\text{out}}(u)$:
     $$PR(v) = \frac{1 - \alpha}{n} + \alpha \sum_{u \in N^-(v)} \frac{PR(u)}{k_{\text{out}}(u)}$$
     Dampens spam-farm hubs that link out to 10,000 random accounts (`1 / 10,000` vote each!).

---

## 2. Community Detection & Modularity ($Q$)
**Modularity $Q \in [-0.5, 1.0]$** compares the observed fraction of edges falling *inside* communities against the expected fraction under a random edge wiring keeping identical node degrees:
$$Q = \frac{1}{2|E|} \sum_{i,j} \left[A_{ij} - \frac{k_i k_j}{2|E|}\right] \delta(c_i, c_j)$$
- $Q > 0.3$ commonly indicates noticeable modular substructure.
- **Resolution Limit Caveat**: Maximizing $Q$ can accidentally merge small genuine tight communities into giant super-clusters when $|E|$ is huge! Inspect actual shared topics inside each cluster (`06-07`).

---

## 3. Why Centrality $\ne$ Influence, Leadership, or Malice
**Every beginner SOCMINT analyst must memorize these three counterexamples:**
1. **The News Wire / Journalist Hub**: Mainstream reporters and wire services sit at the absolute top of `in-degree` and `PageRank` simply because thousands of people quote or criticize public news.
2. **The Fact-Checker Bridge**: A bilingual OSINT researcher translating posts between two communities often scores #1 in **betweenness centrality**—yet exerts zero authority over either faction!
3. **Hyperactive Reply Spammer**: An automated scraper spamming replies scores extreme `out-degree`, while contributing zero human persuasion.

```bash
# Command Type: Local processing (verified via osint-graph in LAB-06-01)
# Compute exact centralities & communities on committed small synthetic social dataset:
.venv/bin/osint-graph \
  06-social-media-intelligence/datasets/synthetic-social-small/edges.json \
  -o /tmp/m06-graph-metrics.json
```

---

## 4. Knowledge Check
1. **Why does PageRank divide a node's weight by its out-degree $k_{\text{out}}(u)$, unlike raw eigenvector centrality?**
   - *Answer*: Dividing by $k_{\text{out}}(u)$ prevents a single hyper-active account following or mentioning thousands of users from passing huge full-strength centrality votes to every recipient.
2. **Account `V` has the highest betweenness centrality in an interaction graph. Does that prove `V` coordinates the group?**
   - *Answer*: No—`V` may simply be a journalist, cross-language translator, or critical reply account bridging two otherwise separate discussion clusters.

---

## 5. Key Takeaways & References
- Compute multiple centrality lenses (`in-degree`, `out-degree`, `betweenness`, `PageRank`) rather than trusting one scalar score.
- Verify modular communities semantically before claiming ideological or operational coordination.

**References:**
- `M06-REF-11`: Brandes (2001) Betweenness Centrality Algorithm
- `M06-REF-01`: NetworkX Centrality Algorithms

**Next Recommended Lesson:** [06-06: Temporal Analysis and Activity Patterns](06-06-temporal-analysis-and-activity-patterns.md)
