# Module 06 — Glossary

- **Amplification Ring**: Tightly coupled group of accounts repeatedly reposting identical hashtags, URLs, or phrasing within narrow time windows.
- **Betweenness Centrality**: Fraction of shortest paths across all node pairs $(s, t)$ that pass through node $v$: $C_B(v) = \sum_{s \ne v \ne t} \frac{\sigma_{st}(v)}{\sigma_{st}}$.
- **C2PA (Coalition for Content Provenance and Authenticity)**: Cryptographic standard embedding signed manifest assertions (Content Credentials) tracking media capture and edit provenance.
- **Circular Reporting**: Illusion of multi-source corroboration created when separate social posts trace back to a single unverified origin claim.
- **Closeness Centrality**: Inverse average shortest-path distance from node $v$ to all other reachable nodes.
- **Community Modularity ($Q$)**: Quality metric comparing intra-community edge density against a random null model with identical degree sequence.
- **Coordinated Inauthentic Behavior (CIB)**: Deceptive synchronized social activity masking common control to artificially manufacture consensus or amplify narratives.
- **Cosine Similarity**: Normalized dot product between TF-IDF document vectors bounded in $[0, 1]$ measuring lexical overlap independent of document length.
- **Eigenvector Centrality / PageRank**: Recursive centrality weighting connections by neighbors' importance (PageRank adds damping factor $\alpha \approx 0.85$ and divides by out-degree to prevent dead-end/hub distortion).
- **Sampling Bias**: Systematic distortion introduced when API filters, rate limits, deleted posts, or recommendation feeds produce an unrepresentative subset of platform discourse.
- **TF-IDF (Term Frequency–Inverse Document Frequency)**: Statistic weighting words frequent in one post (`TF`) yet rare across the broader corpus (`IDF`).
- **Z-Score Burst Detection**: Flagging time bins where volume exceeds rolling baseline mean by $\ge k$ standard deviations: $z_t = \frac{x_t - \mu}{\sigma}$.
