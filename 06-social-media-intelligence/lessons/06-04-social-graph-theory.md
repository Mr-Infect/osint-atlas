# Lesson 06-04: Social Graph Theory

**Lesson ID:** `06-04` | **Estimated Duration:** 90 minutes | **Prerequisites:** `06-02`

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Represent social interaction networks formally as **undirected**, **directed ($G = (V, E)$)**, **weighted**, and **multigraph** structures using both **adjacency matrices** and **adjacency lists**.
2. Compute **in-degree ($k_{\text{in}}$)**, **out-degree ($k_{\text{out}}$)**, **graph density**, **connected components**, and **shortest path distances ($d(u,v)$)** manually on small graphs before running software.
3. Explain **sparsity** in real social networks and why adjacency lists beat $n \times n$ dense matrices on 10,000+ accounts.
4. Model **bipartite graphs** (`Account <-> Hashtag` or `Account <-> Domain`) and carefully diagnose projection artifacts!

---

## 1. Formal Graph Taxonomy in SOCMINT
A graph $G = (V, E)$ consists of vertices (nodes) $V$ (accounts, posts, hashtags, domains) and edges $E$ connecting pairs of nodes:

| Graph Model | Edge Definition | SOCMINT Use Case | Critical Watchout |
|---|---|---|---|
| **Undirected Simple Graph** | Unordered pair $\{u, v\}$ | Symmetric co-hashtag or mutual follow graphs | Loses who initiated vs who amplified (`src -> dst`) |
| **Directed Graph (Digraph)** | Ordered pair $(u, v)$ | Reposts (`amplifier -> original_author`), follows, replies | Essential for separating *broadcasters* from *audiences* |
| **Weighted Graph** | Edge $(u, v, w)$ ($w > 0$) | Count of reposts or replies from $u$ to $v$ | Shortest-path algorithms (`Dijkstra`) assume weights = *costs* unless inverted (`1/w`)! |
| **Multigraph (`MultiDiGraph`)** | Multiple distinct parallel edges $(u, v, \text{type})$ | Preserving separate `repost`, `reply`, `mention` ties simultaneously | Needs projection/aggregation before computing simple density |
| **Bipartite Graph** | Two disjoint node sets $U, V$ with edges strictly between $U$ and $V$ | `Accounts <-> Hashtags` or `Accounts <-> Shared URLs` | Projecting onto `Accounts-only` via shared `#news` creates dense fake cliques! |

---

## 2. Adjacency Representations: Matrix vs. List

Consider a 4-account directed repost network where arrows mean `"u reposted v"`:
Edges: $(A, B)$, $(A, C)$, $(B, C)$, $(D, C)$.

### Adjacency Matrix $M$ ($M_{uv} = 1$ if edge $u \to v$)
| | **A** | **B** | **C** | **D** | Out-Degree $k_{\text{out}}$ |
|---|---|---|---|---|---|
| **A** | 0 | 1 | 1 | 0 | **2** |
| **B** | 0 | 0 | 1 | 0 | **1** |
| **C** | 0 | 0 | 0 | 0 | **0** |
| **D** | 0 | 0 | 1 | 0 | **1** |
| **In-Degree $k_{\text{in}}$** | **0** | **1** | **3** | **0** | $|E| = 4$ |

- Row sums give **$k_{\text{out}}(u)$** (how actively $u$ amplifies others: `A` boosts twice!).
- Column sums give **$k_{\text{in}}(v)$** (how much attention $v$ receives: `C` receives 3 boosts!).

### Memory Scaling: Why Adjacency Lists Win
For $|V| = 100{,}000$ accounts, an $n \times n$ matrix stores $10^{10}$ entries (`~80 GB` RAM in 64-bit floats—impossible on a student laptop!), even though typical sparse social graphs have average degree $\approx 15$ (`~1.5M` edges $\approx 80\text{ MB}$ in adjacency lists / GraphML!).

---

## 3. Core Structural Metrics (Manually Worked)

Using the 4-node directed graph above ($n = 4$, $|E| = 4$):
1. **Directed Graph Density**: Fraction of all $n(n - 1)$ possible directed edges present:
   $$\rho_{\text{dir}} = \frac{|E|}{n(n - 1)} = \frac{4}{4 \times 3} = \frac{4}{12} = 0.333$$
   *(For undirected simple graphs, maximum edges is $\frac{n(n-1)}{2}$.)*
2. **Connected Components**:
   - **Weakly Connected Component (WCC)**: Treats edges as undirected—here `{A, B, C, D}` form `1` WCC of size `4`.
   - **Strongly Connected Component (SCC)**: Every pair $u, v$ has directed paths $u \leadsto v$ AND $v \leadsto u$. Since there are no cycles here, each node `{A}`, `{B}`, `{C}`, `{D}` is its own size-1 SCC!
3. **Shortest Path Distance $d(u, v)$**:
   - $d_{\text{dir}}(A, C) = 1$ (direct edge $A \to C$, while $A \to B \to C$ has length $2$).
   - $d_{\text{dir}}(C, A) = \infty$ (no directed return path!).

```bash
# Command Type: Local processing (verify adjacency degree counts deterministically in Python)
.venv/bin/python -c '
edges = [("A", "B"), ("A", "C"), ("B", "C"), ("D", "C")]
nodes = ["A", "B", "C", "D"]
out_deg = {n: sum(1 for u, _ in edges if u == n) for n in nodes}
in_deg  = {n: sum(1 for _, v in edges if v == n) for n in nodes}
print("Out-degree (amplifiers):", out_deg)
print("In-degree  (targets)   :", in_deg)
print("Directed density       :", round(len(edges) / (len(nodes) * (len(nodes) - 1)), 3))
'
```

---

## 4. Knowledge Check
1. **In a directed repost graph (`src reposted dst`), what real-world behavior does high `out-degree` vs high `in-degree` indicate?**
   - *Answer*: High `out-degree` identifies heavy amplifiers/reposters (`src` shares lots of accounts); high `in-degree` identifies heavily amplified sources (`dst` is echoed by many distinct accounts).
2. **Why should analysts be cautious projecting a bipartite `Account <-> Hashtag` graph into an `Account <-> Account` clique?**
   - *Answer*: Linking every pair of strangers who both used one viral breaking hashtag (`#TransitStrike`) artificially creates a massive dense clique indistinguishable visually from a coordinated bot ring unless weighted/filtered against baseline rates!

---

## 5. Key Takeaways & References
- Model directionality (`repost` vs `reply`) cleanly using adjacency lists.
- Calculate $k_{\text{in}}$, $k_{\text{out}}$, density, WCC/SCC, and shortest paths carefully before running automated layouts.

**References:**
- `M06-REF-01`: NetworkX Graph & DiGraph Reference (https://networkx.org/documentation/)

**Next Recommended Lesson:** [06-05: Network Centrality and Community Analysis](06-05-network-centrality-and-community-analysis.md)
