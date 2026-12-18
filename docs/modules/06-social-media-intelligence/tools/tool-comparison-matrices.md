# Module 06 — SOCMINT Tool & Technique Comparison Matrices

Use these decision matrices to pick the smallest, most reproducible tool for your PIR and hardware budget (`4–8 GB RAM`), rather than defaulting to bloated GUIs or opaque cloud scores.

## 1. Graph Analysis Tools

| Tool | Model / Scale Limit (8 GB RAM) | Strengths | Limitations | When NOT to Use |
|---|---|---|---|---|
| `osint-graph` (stdlib) | Scripted CLI; ~50k edges cleanly | Zero external deps, Brandes betweenness, PageRank, GraphML + JSON + SVG | Not an interactive drag-and-drop canvas | Interactive visual exploration of 10k-node subgraphs |
| **NetworkX** | Pure Python; ~50k–200k edges | Gold-standard reproducible Python API (`centrality`, `louvain`, `bipartite`) | Single-core Python memory overhead above ~500k edges | Multi-million-edge raw streams |
| **Gephi** | Desktop JVM (`OpenGL`); ~100k nodes | Interactive ForceAtlas2, modularity coloring, SVG/PDF export | Stochastic layouts mislead proximity perception; heavy JVM RAM | Automated CI pipelines or repeatable scoring |
| **Cytoscape** | Desktop JVM; ~50k–100k nodes | Crisp directed multi-attribute styling, tabular edge filtering | Steeper UI learning curve outside bioinformatics | Headless batch pipelines |

## 2. Text Processing & NLP Libraries

| Library | Speed & Memory | Analytical Role | Key Failure Mode | When NOT to Use |
|---|---|---|---|---|
| `osint-narrative` | Stdlib-only, instant `<10 MB` RAM | Tokenization, n-grams, TF-IDF cosine clustering, lexicon polarity | English-skewed baseline lexicon; lacks deep syntax parsing | Non-English morphology or sarcasm inference |
| **NLTK** | Moderate CPU; modular corpora | Classical tokenizers, n-grams, stopwords, teaching NLP internals | Requires explicit corpus downloads (`stopwords`, `punkt`); older API | High-throughput NER production pipelines |
| **spaCy** | Fast Cython; `~50–500 MB` model RAM | POS tagging, dependency parsing, lemmatization, multilingual NER | Pretrained models still struggle on heavy microblog slang/emojis | Unannotated tiny 50-post datasets where regex/TF-IDF suffices |
| **scikit-learn** | Fast sparse NumPy/SciPy | Scalable `TfidfVectorizer`, cosine matrices, k-means/DBSCAN clustering | Sparse bag-of-words misses word-order negation unless n-grams added | Claiming semantic truthfulness from cluster proximity |
| **VADER** | Instant rule engine | Social short text, caps/punctuation/negation handling | Breaks on **sarcasm**, jargon (`attack`), and non-English feeds | Non-English posts or formal advisory text |

## 3. Visualization Tools

| Tool | Output Artifact | Best For | Limitations |
|---|---|---|---|
| **Matplotlib** | Static PNG / SVG / PDF | Publication-ready timelines, burst z-score charts, degree histograms | Not interactive zoomable |
| **Plotly** | Interactive HTML / SVG | Hoverable time-series bursts and scatter plots offline (`zero cloud required`) | Heavy JSON HTML files above `100k` points |
| **Gephi / Cytoscape** | Interactive canvas / Vector SVG | Network cluster exploration (`GraphML` from `osint-graph`) | Force layouts distort closeness perception |

## 4. Public Data Collection Approaches

| Approach | Completeness | Policy / OPSEC Safety | Recommended Tooling |
|---|---|---|---|
| **Official Public / Research API** | Documented quotas & explicit cursors | Highest (`terms-compliant`) | `osint-collect` (`api_collector`), `HTTPX` |
| **Public RSS / Atom / ActivityPub Feeds** | High for active publishers | Very high (intended syndication) | `osint-rss` |
| **Controlled Browser Capture** | Captures rendered context + hashes | Medium (explicit rate discipline, zero login bypass) | `Playwright` (read-only), `ArchiveBox` |
| **Synthetic Offline Fixtures** | Deterministic 100% reproducible | 100% safe learning baseline | `osint-soc-gen` (`LAB-06-01..05`) |

## 5. Narrative Analysis Techniques

| Technique | Answers What Question? | Main Trap |
|---|---|---|
| **Word / Hashtag Frequency** | Which terms spiked in volume? | Ignores coordinated copy-paste vs organic diversity |
| **TF-IDF + Cosine Similarity** | Which posts copy exact/near-identical phrasing templates? | Mistakes shared website "Share" buttons for covert ops without provenance checks |
| **Lexicon Sentiment (`VADER`)** | Surface lexical positivity/negativity shifts | Sarcasm, target ambiguity, security jargon bias |
| **Origin-Chain Reconstruction** | Where did a viral claim originate (`t_0`)? | Requires timestamps + archival snapshots (`06-11`), not NLP alone |
