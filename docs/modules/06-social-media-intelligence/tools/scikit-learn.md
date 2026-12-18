# Tool Guide: scikit-learn (Text Feature Extraction & Clustering Mode)

- **Official Documentation:** https://scikit-learn.org/stable/modules/feature_extraction.html
- **License:** BSD 3-Clause | **Last Verified:** `2026-12-17`
- **Associated Module & Labs:** Module 06 (`06-07`, `06-10`), `LAB-06-03`

## 1. Purpose in SOCMINT Narrative Analysis
`sklearn.feature_extraction.text.TfidfVectorizer` converts thousands of posts into sparse L2-normalized TF-IDF matrices cleanly, while `cosine_similarity` / `MiniBatchKMeans` / `DBSCAN` identify narrative phrase clusters and copypasta blocks within seconds on standard CPUs.

## 2. Key Parameters & Analytical Traps (`Local processing`)
```python
# scikit-learn equivalent of OSINT-ATLAS's stdlib osint-narrative engine:
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.metrics.pairwise import cosine_similarity
# vec = TfidfVectorizer(ngram_range=(1, 2), min_df=2, max_df=0.85, stop_words="english")
# X = vec.fit_transform(texts)
# sim = cosine_similarity(X)
```
- `max_df=0.85`: Drops ubiquitous topic words present in nearly every collected post (e.g., if you queried `#TransitStrike`, `"transit"` appears everywhere with zero discriminating signal!).
- **Clustering Trap**: `KMeans(n_clusters=k)` forces *every* noisy post into one of `k` buckets even when posts are unrelated singletons—spot-check cluster intra-cosine similarity (`>= 0.4`) or use thresholded similarity graphs (`osint-narrative`).
