# Module 06 — SOCMINT Analysis Cheat Sheet

## 1. Graph Centrality Formulas (Undirected / Directed)
- **Normalized Degree Centrality**: $C_D(v) = \frac{\deg(v)}{n - 1}$ (Separately track $k_{\text{in}}$ audience vs $k_{\text{out}}$ broadcast!)
- **Betweenness Centrality**: $C_B(v) = \sum_{s \ne v \ne t} \frac{\sigma_{st}(v)}{\sigma_{st}}$ (High even when $\deg(v) = 2$ if bridging two disconnected communities!)
- **Closeness Centrality**: $C_C(v) = \frac{n - 1}{\sum_{u \ne v} d(v, u)}$ (Disconnected graphs require harmonic centrality or largest-component normalization!)
- **PageRank**: $PR(v) = \frac{1 - \alpha}{n} + \alpha \sum_{u \in N^-(v)} \frac{PR(u)}{k_{\text{out}}(u)}$ ($\alpha = 0.85$)

## 2. Temporal Anomaly Z-Score
$$z_t = \frac{x_t - \mu_{\text{baseline}}}{\sigma_{\text{baseline}}}$$
- Always normalize timestamps to **UTC** and check breaking-news events before labeling synchronized $z > 3.0$ bursts as "bot swarms".

## 3. Text & Narrative Similarity
- **TF-IDF**: $\text{tfidf}(t, d) = \text{tf}(t, d) \cdot \log\left(\frac{N + 1}{\text{df}(t) + 1}\right)$
- **Cosine Similarity**: $\cos(\mathbf{a}, \mathbf{b}) = \frac{\mathbf{a} \cdot \mathbf{b}}{\|\mathbf{a}\| \|\mathbf{b}\|}$ (`>= 0.85` flags likely template copypasta!).

## 4. Verification Before Escalation
- Automated metrics ("bot score", "VADER compound", "PageRank") = **Triage Leads ONLY**.
- Must evaluate **organic synchronization**, **sampling bias**, **sarcasm**, and **primary origin chains** before publishing attribution conclusions.
