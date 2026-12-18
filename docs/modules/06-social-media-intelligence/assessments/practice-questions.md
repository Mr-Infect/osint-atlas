# Module 06: Social Media Intelligence Assessment

Total verified original practice questions: **50**.
Run interactively via CLI: `.venv/bin/osint-exam --module 06 --count 10`.

## 1. `M06-Q001` (GOSI-OBJ-05 | beginner)

Why should SOCMINT data models join historical posts on immutable `account_id` keys rather than mutable usernames (`handle`)?

- **A**: Users frequently change or surrender handles over time, whereas immutable numeric/UUID account IDs maintain continuity of the underlying container.
- **B**: Mutable usernames are always encrypted with SHA-256.
- **C**: Numeric IDs reveal exact physical street coordinates.
- **D**: Handles cannot contain lowercase letters.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Joining on immutable platform `account_id` prevents breaking timeline continuity when accounts rename themselves.

    - **Why B is incorrect**: Usernames are plaintext display strings.
    - **Why C is incorrect**: Numeric IDs reflect registration sequence or database shards, not location.
    - **Why D is incorrect**: Lowercase characters are normal in handles.

## 2. `M06-Q002` (GOSI-OBJ-05 | beginner)

In an interaction graph, what critical semantic error occurs when `repost` and `reply` edges are merged into one unlabelled edge type?

- **A**: Fact-checkers and critics replying to refute a claim become indistinguishable from supporters actively amplifying it.
- **B**: SQLite refuses to index more than one edge type.
- **C**: Graph density always jumps to 1.0.
- **D**: UTC timestamps shift to local time.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Replies regularly convey disagreement or correction, whereas reposts spread visibility; edge semantics keep those roles distinct.

    - **Why B is incorrect**: SQLite stores any number of distinct edge_type strings cleanly.
    - **Why C is incorrect**: Density counts present vs possible pairs regardless of label merging.
    - **Why D is incorrect**: Edge typing does not modify timestamp formatting.

## 3. `M06-Q003` (GOSI-OBJ-01 | beginner)

What is sampling bias in public social media API collection?

- **A**: Systematic distortion caused by API rate limits, algorithmic relevance ranking, federation visibility gaps, or keyword exclusions that prevent the capture from representing all discourse.
- **B**: Measuring SHA-256 hashes of every downloaded file.
- **C**: Sorting posts chronologically from oldest to newest.
- **D**: Removing stop words from English text.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Rate-capped or 'Top' endpoints return incomplete, engagement-skewed subsets rather than true random population samples.

    - **Why B is incorrect**: Hashing establishes evidence integrity, not sampling bias.
    - **Why C is incorrect**: Chronological sorting avoids relevance skew.
    - **Why D is incorrect**: Stopword removal is an NLP preprocessing choice.

## 4. `M06-Q004` (GOSI-OBJ-05 | beginner)

Why are adjacency lists preferred over dense $n \times n$ adjacency matrices for 100,000-node social graphs on student hardware?

- **A**: Social graphs are sparse; a dense $100{,}000 \times 100{,}000$ float matrix requires ~80 GB of RAM mostly storing zeros, whereas adjacency lists store only actual edges (~MBs).
- **B**: Adjacency matrices cannot encode directed graphs.
- **C**: Python lacks list structures.
- **D**: Adjacency lists run PageRank in O(1) time without iterations.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Sparse representations scale memory as $O(|V| + |E|)$ instead of $O(|V|^2)$, fitting comfortably on 4–8 GB laptops.

    - **Why B is incorrect**: Asymmetric matrices encode directed edges cleanly, just with $O(n^2)$ space cost.
    - **Why C is incorrect**: Python lists and dicts are core built-in types.
    - **Why D is incorrect**: PageRank still iterates over active edges in $O(k(|V| + |E|))$ time.

## 5. `M06-Q005` (GOSI-OBJ-05 | beginner)

What does an elevated `in_degree` count represent in a directed repost graph (`src -> reposted -> dst`)?

- **A**: How many distinct accounts amplified (`reposted`) posts originating from `dst`.
- **B**: How many posts `dst` deleted.
- **C**: Whether `dst` lives in UTC+0.
- **D**: The total character length of `dst`'s bio.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    In-degree counts incoming edges (`src -> dst`), measuring how frequently others boost or target node `dst`.

    - **Why B is incorrect**: Deleted posts reduce observable counts rather than raising `in_degree`.
    - **Why C is incorrect**: Graph edges do not encode user time zones directly.
    - **Why D is incorrect**: Bio string length is an attribute, not an edge count.

## 6. `M06-Q006` (GOSI-OBJ-05 | beginner)

What is the key difference between a weakly connected component (WCC) and a strongly connected component (SCC) in a directed graph?

- **A**: WCC ignores arrow directions when checking connectivity, whereas SCC requires mutual directed paths (`u ~> v` and `v ~> u`) between every pair in the component.
- **B**: SCC requires edge weights above 100.
- **C**: WCC includes only self-loops.
- **D**: They are identical for directed acyclic graphs.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    In a directed acyclic broadcast tree (`A -> B -> C`), all nodes form 1 WCC, while each node forms its own singleton SCC because arrows never cycle back.

    - **Why B is incorrect**: Connectivity does not depend on numeric edge weights.
    - **Why C is incorrect**: Self-loops do not define WCC.
    - **Why D is incorrect**: DAGs show maximal divergence between WCC (giant tree) and SCC (singletons).

## 7. `M06-Q007` (GOSI-OBJ-05 | beginner)

Why must every social post timestamp be converted into UTC before building diurnal 24-hour activity histograms?

- **A**: Unnormalized local timezone offsets (`-05:00`, `+02:00`) shift apparent sleep troughs across accounts and align false bursts across different hours.
- **B**: ISO 8601 forbids timezone strings.
- **C**: UTC compresses JSON files by 50%.
- **D**: Standard deviation cannot run on negative offsets.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Unifying onto UTC preserves physical simultaneity across global regions before any timezone inference or burst binning begins.

    - **Why B is incorrect**: ISO 8601 explicitly standardizes `Z` and `+/-HH:MM` offsets.
    - **Why C is incorrect**: UTC conversion standardizes semantics, not compression.
    - **Why D is incorrect**: Statistics run on elapsed seconds once correctly converted.

## 8. `M06-Q008` (GOSI-OBJ-05 | beginner)

What does TF-IDF measure when scoring terms across a collected corpus of social posts?

- **A**: Words frequent within a post/subset (`TF`) yet uncommon across all background posts (`IDF`), downweighting ubiquitous corpus words.
- **B**: Cryptographic signatures on C2PA manifests.
- **C**: Exact pixel compression inside JPEG avatars.
- **D**: Account registration age in days.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    TF-IDF highlights distinctive narrative terms while suppressing common filler vocabulary shared across nearly every collected document.

    - **Why B is incorrect**: C2PA verifies media signatures, unrelated to term frequencies.
    - **Why C is incorrect**: TF-IDF operates on text tokens, not image pixels.
    - **Why D is incorrect**: Account age is metadata, not document vocabulary weighting.

## 9. `M06-Q009` (GOSI-OBJ-05 | beginner)

If 80 union members transparently coordinate `#FairTransitNow` posts at 18:00 UTC using their real personal accounts, how is that classified under CIB definitions?

- **A**: Coordinated authentic behavior—acting together openly is NOT inauthentic manipulation.
- **B**: Confirmed Coordinated Inauthentic Behavior (CIB).
- **C**: Illegal computer intrusion.
- **D**: C2PA signature forgery.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    CIB requires *both* hidden coordination AND deceptive/inauthentic identity or falsified grassroots claims; transparent public campaigns are authentic civic engagement.

    - **Why B is incorrect**: Inauthenticity/deception is absent.
    - **Why C is incorrect**: Posting public hashtags violates zero security laws.
    - **Why D is incorrect**: No media manifest tampering occurred.

## 10. `M06-Q010` (GOSI-OBJ-05 | beginner)

What does the absence of a C2PA Content Credential manifest in a downloaded social media photo prove?

- **A**: Nothing conclusive—social platforms, messaging apps, and screenshots routinely strip C2PA metadata from real camera photographs.
- **B**: Conclusive proof the image was generated by diffusion AI.
- **C**: Conclusive proof the poster lied about the location.
- **D**: That the file lacks valid UTF-8 encoding.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Missing C2PA manifests reflect widespread platform stripping and uncertified legacy cameras; only present cryptographic mismatches (`Invalid`) prove post-signing alteration.

    - **Why B is incorrect**: Absence of provenance metadata does not prove synthetic generation.
    - **Why C is incorrect**: Location context requires visual/chronological verification (`Module 07`).
    - **Why D is incorrect**: Images are binary containers (`JPEG`/`PNG`), not UTF-8 text.

## 11. `M06-Q011` (GOSI-OBJ-03 | intermediate)

For a 4-node directed graph with `n = 4` nodes and `4` unique directed edges (`(A,B), (A,C), (B,C), (D,C)`), what is the directed graph density?

- **A**: `0.333` (`4 / 12`)
- **B**: `0.667` (`4 / 6`)
- **C**: `0.250` (`4 / 16`)
- **D**: `1.000`

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Without self-loops, `n(n - 1) = 4 * 3 = 12` possible directed edges exist; `4 / 12 = 0.333`.

    - **Why B is incorrect**: `n(n-1)/2 = 6` applies only to *undirected* simple graphs.
    - **Why C is incorrect**: `n^2 = 16` includes disallowed self-loops.
    - **Why D is incorrect**: Only complete graphs reach density `1.0`.

## 12. `M06-Q012` (GOSI-OBJ-05 | intermediate)

Why does Bridge node `B` connecting two dense 20-node clusters via just two edges (`deg = 2`) often achieve higher Brandes betweenness centrality than cluster hubs of degree 15?

- **A**: Every shortest path between Cluster 1 (20 nodes) and Cluster 2 (20 nodes) (`20 * 20 = 400` pairs) must pass through `B`, whereas intra-cluster nodes only mediate local triangles.
- **B**: Betweenness divides centrality by degree squared.
- **C**: Brandes weights lower-degree nodes artificially by `10x`.
- **D**: Hubs inside triangles have zero PageRank.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Betweenness measures cross-network shortest-path brokerage (`sigma_st(v) / sigma_st`), not local neighbor count.

    - **Why B is incorrect**: Betweenness sums shortest-path fractions without degree division.
    - **Why C is incorrect**: Brandes treats all vertices identically.
    - **Why D is incorrect**: Cluster hubs usually enjoy high PageRank and degree.

## 13. `M06-Q013` (GOSI-OBJ-05 | intermediate)

What advantage does PageRank offer over standard Eigenvector centrality in directed interaction graphs containing spam hubs and sinks?

- **A**: PageRank teleports (`1 - alpha`) so nodes in directed trees don't collapse to zero, and divides each node's passed rank by `out_degree` so high-volume follow spammers dilute their vote.
- **B**: PageRank deletes all edges with weight 1.
- **C**: Eigenvector centrality ignores edge directions.
- **D**: PageRank automatically identifies AI-generated images.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Teleportation + `1 / k_out` normalization stabilizes directed acyclic graphs and dampens indiscriminate mass-reposters.

    - **Why B is incorrect**: PageRank incorporates every edge in the graph.
    - **Why C is incorrect**: Directed eigenvector centrality exists (right/left eigenvectors), though sinks collapse scores.
    - **Why D is incorrect**: PageRank operates purely on link topology.

## 14. `M06-Q014` (GOSI-OBJ-03 | intermediate)

When calling `nx.betweenness_centrality(G, weight='repost_count')` on a social graph where larger `repost_count` indicates *stronger* collaboration, what subtle bug happens?

- **A**: NetworkX interprets `weight` as path *distance cost*, mistakenly treating 50 shared reposts as 50x *farther apart* than 1 repost; pass `distance = 1.0 / weight` instead.
- **B**: NetworkX raises a syntax error on integer attributes.
- **C**: It deletes negative edges automatically.
- **D**: Modularity Q drops to `-1.0`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Shortest-path weights represent edge traversal cost; inverse transformations convert tie strength into path proximity.

    - **Why B is incorrect**: Integer weights run silently—producing inverted centrality rankings!
    - **Why C is incorrect**: Counts are non-negative.
    - **Why D is incorrect**: Modularity uses weight as tie strength, opposite of shortest-path distance.

## 15. `M06-Q015` (GOSI-OBJ-03 | intermediate)

Why does `osint-temporal` fill missing quiet hours with explicit `0` post counts (`bin_count` includes empty bins) before computing baseline mean and standard deviation?

- **A**: Omitting zero-activity hours inflates baseline mean artificially and distorts variance, hiding genuine bursts relative to normal quiet intervals.
- **B**: SVG requires 24 integer squares.
- **C**: UTC forbids gaps between timestamps.
- **D**: SQLite removes NULL rows silently.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Continuous uniform time grids ensure z-score baselines reflect full elapsed timeline behavior rather than only busy slices.

    - **Why B is incorrect**: SVG bars scale dynamically to any bin count.
    - **Why C is incorrect**: Timestamp streams naturally contain idle gaps.
    - **Why D is incorrect**: This statistical issue stems from non-uniform grouping, not SQLite NULLs.

## 16. `M06-Q016` (GOSI-OBJ-03 | intermediate)

In `TfidfVectorizer`, what is the purpose of setting `max_df=0.85` when analyzing posts pulled from a single hashtag search (`#GridAudit2026`)?

- **A**: It drops terms appearing in >85% of documents (such as the search query hashtag itself) because ubiquitous query terms carry zero power to differentiate sub-narratives.
- **B**: It removes all posts older than 85 days.
- **C**: It deletes non-English scripts automatically.
- **D**: It caps cosine similarity at 0.85.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Words forced into nearly every document by collection filters skew vector norms without distinguishing distinct messaging templates.

    - **Why B is incorrect**: `max_df` filters document frequency ratio, not timestamps.
    - **Why C is incorrect**: Language detection requires separate metadata (`lang`).
    - **Why D is incorrect**: Cosine ranges up to `1.0` regardless of `max_df`.

## 17. `M06-Q017` (GOSI-OBJ-05 | intermediate)

Why does standard English stopword removal (`stopwords = {'the', 'and', 'not', 'no'}`) corrupt short social sentiment or stance classification?

- **A**: Dropping negation markers (`not`, `no`, `never`) flips negative verdicts like `'the service is not good'` into `'service good'` (`Positive`)!
- **B**: It converts hashtags into mentions.
- **C**: Stopwords inflate cosine norms above 2.0.
- **D**: Python removes punctuation after stopword filtering.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Preserving negation tokens (`not`, `never`, `no`) prevents polarity inversion during stance and lexicon scoring.

    - **Why B is incorrect**: Token types stay separate.
    - **Why C is incorrect**: L2-normalized cosine similarity stays bounded in `[0, 1]`.
    - **Why D is incorrect**: Tokenization happens before stopword checks.

## 18. `M06-Q018` (GOSI-OBJ-05 | intermediate)

When exporting interactive Plotly HTML reports (`fig.write_html(...)`) inside an air-gapped or OPSEC-sensitive workspace, why set `include_plotlyjs=True` instead of `'cdn'`?

- **A**: Embedding JS locally prevents opening the HTML file from making external network requests to `cdn.plot.ly` (preventing telemetry leaks and working offline).
- **B**: Using CDN breaks UTF-8 fonts.
- **C**: `include_plotlyjs=True` encrypts the JSON data with GPG.
- **D**: Plotly disables hover tooltips unless connected to CDN.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Self-contained HTML preserves investigator OPSEC (`Module 02`) and offline reproducibility.

    - **Why B is incorrect**: CDN vs local bundle handles the exact same JS renderer.
    - **Why C is incorrect**: Embedded JS is unencrypted client rendering code.
    - **Why D is incorrect**: Tooltips work fully offline when bundled.

## 19. `M06-Q019` (GOSI-OBJ-05 | intermediate)

Why does VADER fail systematically on sarcastic posts such as `'Wait—another 45-minute signal fault?! Truly world-class efficiency today!'`?

- **A**: Lexicon rules register strongly positive words (`world-class`, `efficiency`) plus exclamation marks without modeling pragmatic irony over negative events.
- **B**: VADER crashes on em-dashes.
- **C**: Exclamation marks subtract `-2.0` per character.
- **D**: VADER drops words longer than 8 letters.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Exclamation emphasis actually *amplifies* surface lexical positivity in VADER, misscoring obvious sarcasm as praise!

    - **Why B is incorrect**: VADER skips unknown punctuation gracefully.
    - **Why C is incorrect**: Exclamation marks intensify existing sentiment polarity rather than subtracting.
    - **Why D is incorrect**: Word length has no upper cutoff.

## 20. `M06-Q020` (GOSI-OBJ-05 | intermediate)

What happens in bipartite projection (`Account <-> Hashtag` projected onto `Account <-> Account`) if 5,000 unrelated accounts all mention generic hashtag `#News` once?

- **A**: It creates `(5,000 * 4,999 / 2) = 12.5 million` dense clique edges linking total strangers, masking real specialized communities.
- **B**: Projection deletes accounts that post more than once.
- **C**: Modularity Q rises to `1.0` automatically.
- **D**: Hashtags convert into directed repost trees.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    High-degree hub tags explode projected cliques; analysts must downweight high-degree tags (`Newman projection`) or filter out generic event tags.

    - **Why B is incorrect**: Projection preserves connected accounts.
    - **Why C is incorrect**: One giant hairball clique actually ruins modular community separation.
    - **Why D is incorrect**: Hashtag co-usage is undirected, unlike temporal repost causality.

## 21. `M06-Q021` (GOSI-OBJ-05 | intermediate)

Why does standard Closeness Centrality fail natively on disconnected graphs unless adjusted via harmonic sum or component scaling (Wasserman-Faust)?

- **A**: Unreachable node pairs have infinite shortest-path distance (`d = inf`), forcing `1 / inf = 0` or division breakdowns without component normalization.
- **B**: Disconnected components have zero nodes.
- **C**: BFS enters an infinite loop on components of size 2.
- **D**: Python cannot represent float division.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Scaling by reachable fraction `r / (n - 1)` (or summing `1 / d(u, v)`) prevents tiny 2-node isolated pairs from scoring perfect `1.0` closeness!

    - **Why B is incorrect**: Isolated pairs are non-empty components.
    - **Why C is incorrect**: BFS terminates cleanly via the `visited` set.
    - **Why D is incorrect**: The issue is mathematical definition across unreachable pairs, not Python arithmetic.

## 22. `M06-Q022` (GOSI-OBJ-05 | intermediate)

What does `osint-graph --edge-type repost` produce compared to running without `--edge-type` on a dataset containing critical fact-check replies?

- **A**: It isolates pure distribution/amplification paths while excluding reply interactions that often represent debate or rebuttal.
- **B**: It merges all communities into 1 block.
- **C**: It sorts nodes alphabetically instead of by PageRank.
- **D**: It converts timestamps into local browser time.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Separating amplification edges (`repost`) from conversational debate (`reply`) prevents misattributing fact-checkers to the rumored community (`LAB-06-01`).

    - **Why B is incorrect**: Filtering cross-community replies often *increases* clean modular cluster separation.
    - **Why C is incorrect**: PageRank ranking continues normally over the filtered subgraph.
    - **Why D is incorrect**: Graph edge filtering touches topology only.

## 23. `M06-Q023` (GOSI-OBJ-03 | intermediate)

Why does `osint-narrative` strip `https://...` URLs cleanly before tokenizing terms, while retaining hashtags `#GridAudit2026`?

- **A**: Random URL path hashes/shorteners add noisy unique tokens to vocabularies, while hashtags explicitly label shared narrative framing.
- **B**: JSON forbids slashes in UTF-8.
- **C**: Shortened URLs cannot be hashed.
- **D**: TF-IDF crashes on `.example` strings.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    URL strings split into meaningless fragments (`https`, `t`, `co`, `x9k2`) unless parsed in dedicated domain-extraction columns.

    - **Why B is incorrect**: JSON handles slashes natively.
    - **Why C is incorrect**: Strings hash normally.
    - **Why D is incorrect**: Tokens containing dots work unless regex splits them intentionally.

## 24. `M06-Q024` (GOSI-OBJ-05 | intermediate)

What is the key caveat when querying a single federated Mastodon instance API (`/api/v1/timelines/tag/...`) during a multi-region event?

- **A**: An unauthenticated instance API returns only posts federated to *that server* (omitting local-only posts and unfederated/blocked instances), creating server-perspective sampling bias.
- **B**: ActivityPub encrypts hashtags with PGP.
- **C**: Mastodon returns binary Parquet blobs.
- **D**: Public tag timelines delete posts older than 60 seconds.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Federation visibility depends on instance relay peers and blocklists—never treat one server's tag timeline as the global fediverse.

    - **Why B is incorrect**: Public posts and hashtags are unencrypted JSON.
    - **Why C is incorrect**: Mastodon REST APIs return JSON arrays.
    - **Why D is incorrect**: Tag timelines remain paginated across archival history.

## 25. `M06-Q025` (GOSI-OBJ-05 | intermediate)

In `c2patool`, what does a `validation_state: 'Invalid'` signature failure indicate vs `No claim found`?

- **A**: `Invalid` proves a C2PA manifest was attached and later tampered with / hash-broken, whereas `No claim found` merely means metadata is absent or stripped.
- **B**: Both mean confirmed AI forgery.
- **C**: `Invalid` means the camera lens was dirty.
- **D**: `No claim found` fails SHA-256 checksum verification.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    A broken cryptographic assertion shows mismatch against signed pixel hashes, whereas missing manifests reflect stripping or uncertified capture devices.

    - **Why B is incorrect**: Missing claims cannot establish tampering.
    - **Why C is incorrect**: Digital manifests verify byte integrity, not optical focus.
    - **Why D is incorrect**: There is no embedded signature to fail when no manifest exists.

## 26. `M06-Q026` (GOSI-OBJ-05 | intermediate)

Account `northwind_transit_desk` ranks `#1` in betweenness centrality across `synthetic-social-small` because commuters repost its updates AND it replied directly to debunk a `#GridAudit2026` rumor. What does its high betweenness show?

- **A**: It acts as a cross-cluster informational bridge (`journalist/fact-checker`), NOT leader or member of the rumor coordination ring.
- **B**: It is the confirmed ringleader of the `#GridAudit2026` botnet.
- **C**: Its account was registered yesterday.
- **D**: Its posts must be removed for spam.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Journalists and debunkers who reply to rumors while serving broad audiences naturally occupy top-betweenness bridge positions (`06-05`, `LAB-06-01`).

    - **Why B is incorrect**: Rebuttal edges (`edge_type=reply`) are the opposite of operational coordination.
    - **Why C is incorrect**: Its `created_utc` history spans years (`1850 days`).
    - **Why D is incorrect**: Fact-checking bridges perform legitimate reporting.

## 27. `M06-Q027` (GOSI-OBJ-05 | intermediate)

At `22:00 UTC`, 18 accounts spike (`z = 4.1`) posting `#TransitUpdate`. Inspecting account metadata shows creation dates spanning `2017–2025`, varied phrasing (`en`, `es`, `fr`), and real shuttle sightings following a confirmed signal fault. How do you classify this burst?

- **A**: Likely organic breaking-event synchronization driven by a real transit delay (`LAB-06-04`), despite exceeding `z >= 2.5`.
- **B**: Coordinated foreign botnet solely because `z = 4.1`.
- **C**: Spanish/French posts prove compromised accounts.
- **D**: Zero-bin padding bug.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Multi-year account diversity, linguistic variance, and alignment with a verified external catalyst explain the high z-score burst cleanly.

    - **Why B is incorrect**: Z-scores detect temporal density, not authenticity or deceit.
    - **Why C is incorrect**: Multilingual commuters naturally post in multiple local languages.
    - **Why D is incorrect**: Burst metrics reflect genuine synchronized user reports.

## 28. `M06-Q028` (GOSI-OBJ-05 | intermediate)

Twelve accounts created within 36 hours of each other post exact 2-template variations of `#GridAudit2026` inside repeating 45-second intervals while only boosting each other. What key analytical limitation remains even after documenting this convergence?

- **A**: Public telemetry proves coordinated behavioral amplification (`Moderate–High Confidence`), yet cannot identify the physical operator behind the accounts without infrastructure links or non-public platform logs.
- **B**: Twelve accounts is mathematically too small for PageRank.
- **C**: Template cosine > 0.90 is illegal to compute.
- **D**: There are zero limitations; exact personal identity is proven.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Epistemic honesty separates observed coordination patterns from hidden operator attribution unless external domains/wallets/identities bridge the gap (`06-10`).

    - **Why B is incorrect**: PageRank works cleanly on graphs of any size >= 2.
    - **Why C is incorrect**: Text similarity metrics are standard analytical methods.
    - **Why D is incorrect**: Overclaiming real-world identity from public timing creates attribution errors.

## 29. `M06-Q029` (GOSI-OBJ-05 | intermediate)

A viral claim `'River Bridge collapsed!'` circulates across 40 accounts sharing an attached maintenance photograph. Backward provenance checks trace all 40 shares to `POST-0000001` (`N = 1`), and the photo SHA-256 matches municipal bulletin `MUNI-2019-RB-07` while live sensors read `OPEN`. What disinformation type occurred?

- **A**: Miscaptioned authentic archival media ('cheapfake') amplified through circular reporting (`LAB-06-05`).
- **B**: Zero-day AI video synthesis.
- **C**: C2PA certificate rollover.
- **D**: Authenticated multi-witness emergency reporting.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Genuine 2019 maintenance photography reused out-of-context in 2026 fools witnesses until checked chronologically against archives and live telemetry.

    - **Why B is incorrect**: Matching a 2019 municipal archive SHA-256 rules out 2026 AI generation.
    - **Why C is incorrect**: Certificate expiry does not explain mislabeled 2019 crisis photos.
    - **Why D is incorrect**: All 40 reposts trace to a single falsified `N = 1` source.

## 30. `M06-Q030` (GOSI-OBJ-05 | intermediate)

An automated dashboard flags an official city emergency alert feed as '100% Bot' because it posts every 15 minutes (`:00, :15, :30, :45`) 24 hours/day. Why should this alert NOT trigger a CIB escalation?

- **A**: Benign disclosed RSS/API utility bots legitimately publish automated municipal telemetry on clockwork 24/7 schedules with transparent organizational disclosure.
- **B**: Bots only post on Tuesdays.
- **C**: Clockwork intervals mean a human typed manually.
- **D**: City alerts cannot use RSS.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Automation without deception serves critical civic public-interest roles; check account disclosure and deceptive identity criteria (`06-09`).

    - **Why B is incorrect**: Bot schedules vary freely by configuration.
    - **Why C is incorrect**: Exact 900-second cadences reflect cron/RSS scripts, which are legitimate when transparently operated.
    - **Why D is incorrect**: Transit and weather agencies routinely bridge official RSS alerts.

## 31. `M06-Q031` (GOSI-OBJ-05 | intermediate)

Twenty citizens share exact word-for-word identical text (`cosine = 0.99`): `'I urge Northwind Transit to fund Station 4 accessibility! https://civic.example/petition?share=1'`. Before inferring astroturfing, what alternative hypothesis must you check?

- **A**: Whether `civic.example/petition` provides a pre-populated 'Click to Share' web button auto-generating identical boilerplate text for real human supporters.
- **B**: Whether UTC clocks drifted by 12 hours.
- **C**: Whether SHA-1 truncated the URL.
- **D**: Whether cosine similarity handles uppercase letters.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Click-to-share buttons organically produce near-1.0 cosine clusters across genuinely independent citizens (`06-07`); inspect account diversity and disclosure next.

    - **Why B is incorrect**: Identical boilerplate phrasing stems from UI sharing templates, not timezone offsets.
    - **Why C is incorrect**: URL parameters (`?share=1`) directly hint at web share widgets.
    - **Why D is incorrect**: TF-IDF folds case cleanly.

## 32. `M06-Q032` (GOSI-OBJ-05 | intermediate)

During a fast-moving rumor investigation, you capture live public social JSON payloads, wait 3 weeks, and notice half the early inflammatory posts have returned `404 Not Found`. Why was preserving raw JSON + SHA-256 at `t_initial` indispensable?

- **A**: Post-hoc collection suffers survivorship bias after user deletions or moderator bans; initial snapshots + manifests prove exactly what appeared publicly at collection time.
- **B**: 404 responses restore deleted images via CDN cache.
- **C**: Hashing prevents users from deleting posts.
- **D**: JSON turns 404 responses into GraphML automatically.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Ephemeral social content disappears swiftly; immediate local capture with SHA-256 integrity protects evidentiary provenance (`06-03`).

    - **Why B is incorrect**: CDNs purge deleted content unpredictably.
    - **Why C is incorrect**: Local hashing records immutable proof of your collected copy without locking remote platforms.
    - **Why D is incorrect**: Formatting requires explicit parsers.

## 33. `M06-Q033` (GOSI-OBJ-05 | intermediate)

A non-native English witness posts an urgent report that a commercial 'AI-Text Detector' scores as `'91% Likely AI-Generated'`. How should an investigative editor treat that detector score?

- **A**: As non-probative weak telemetry—commercial perplexity detectors exhibit high false-positive rates on formal, concise, and ESL human writing (`06-12`); verify facts independently.
- **B**: Reject the witness testimony immediately as a confirmed chatbot.
- **C**: Cite '91% confidence' in your published intelligence brief.
- **D**: Assume VADER confirmed AI authorship.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Independent factual/chronological verification takes precedence over statistically brittle black-box AI-text classifiers.

    - **Why B is incorrect**: Falsely accusing non-native human witnesses based on perplexity heuristics harms real reporting.
    - **Why C is incorrect**: Model raw scores are not calibrated evidentiary confidence.
    - **Why D is incorrect**: VADER measures sentiment tone, not human vs LLM authorship.

## 34. `M06-Q034` (GOSI-OBJ-05 | intermediate)

Analyzing security tweets via VADER produces an `88% Negative` summary during a week when defenders successfully released rapid security patches preventing exploitation. What caused that negative skew?

- **A**: Domain vocabulary bias—standard cybersecurity nouns/verbs (`vulnerability`, `attack`, `breach`, `critical`) carry negative lexicon polarity even in positive remediation updates.
- **B**: SQLite rounded floats downward.
- **C**: Patch numbers count as negative integers.
- **D**: URLs always score `-0.9`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    General social lexicons penalize security terminology regardless of whether the news reports successful mitigation or active harm (`06-08`).

    - **Why B is incorrect**: Precision storage does not flip sentiment sign.
    - **Why C is incorrect**: Lexicon scorers ignore numeric version strings.
    - **Why D is incorrect**: Stripped URLs carry zero lexicon polarity.

## 35. `M06-Q035` (GOSI-OBJ-02 | intermediate)

A research task asks you to map discussion around a local transit failure, and 4 accounts happen to have digits (`citizen_0482`) and default grey icons while posting normal commuter updates over 3 years. What mistake must you avoid?

- **A**: Falsely accusing ordinary privacy-conscious real users of being fake bots simply from default avatars or numeric handle suffixes (`06-09`).
- **B**: Normalizing their UTC timestamps.
- **C**: Counting them in `node_count`.
- **D**: Checking hashtag frequency.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Default avatars and auto-numbered handles occur routinely among real low-customization users and carry near-zero deception value alone.

    - **Why B is incorrect**: UTC normalization is standard hygienic data prep.
    - **Why C is incorrect**: Valid public posts belong in cohort summaries accurately.
    - **Why D is incorrect**: Aggregate hashtag frequency is normal passive analysis.

## 36. `M06-Q036` (GOSI-OBJ-05 | intermediate)

While examining customer complaints in a dataset where `30%` of posts are written in Spanish (`es`), your English sentiment pipeline outputs `Neutral (0.0)` for every Spanish post (`'Demora grave en estacion!'`). What corrective step is required?

- **A**: Segment by detected language (`lang`) so non-English posts emit `unsupported_language` or route to language-specific pipelines instead of polluting English `neutral` buckets.
- **B**: Count every `0.0` row as 'Customers feel satisfied'.
- **C**: Remove Spanish letters using ASCII encoding.
- **D**: Double PageRank damping.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Mixing unscored foreign-language `0.0` defaults into `neutral` systematically misrepresents sentiment across multilingual populations (`LAB-06-03`).

    - **Why B is incorrect**: Zero score on unseen vocabulary indicates missing dictionary coverage, not satisfaction.
    - **Why C is incorrect**: Stripping accents destroys language fidelity without enabling English matching.
    - **Why D is incorrect**: Graph centrality does not translate text.

## 37. `M06-Q037` (GOSI-OBJ-05 | intermediate)

Your `osint-temporal` check flags `03:00–05:00 UTC` quiet hours vs `13:00–17:00 UTC` peak hours on a regional public account claiming to reside in Tokyo (`UTC+9`). Should you immediately treat `13:00–17:00 UTC` as timezone proof?

- **A**: Treat diurnal shifts cautiously—check local sleep correspondence (`13:00Z = 22:00 JST` late evening, `03:00Z = 12:00 JST` midday—which actually *fits* evening commuters or contradicts daytime claims) plus shift teams and scheduled queues.
- **B**: Yes—UTC directly maps every account to London.
- **C**: No—UTC clocks change during summer in Tokyo.
- **D**: Timestamps prove hardware MAC addresses.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Timezone hypotheses must explicitly compute local wall-clock conversions AND evaluate shift schedules or social-media queuing tools.

    - **Why B is incorrect**: UTC is merely the common comparison reference frame, not the user's location.
    - **Why C is incorrect**: Japan observes JST (`UTC+9`) year-round without DST.
    - **Why D is incorrect**: Public post timestamps contain zero MAC layer metadata.

## 38. `M06-Q038` (GOSI-OBJ-01 | intermediate)

A client asks you to quantify total negative backlash to a new civic policy using a free keyword stream that omits negative replies and caps output at 500 recent posts. Which chart title upholds analytical integrity?

- **A**: Disclose explicitly: 'Observed Sample of 500 Recent Public Posts Matching Keyword X (Non-Representative / Subject to API Caps & Lexicon Error)'
- **B**: 'Verified National Public Opinion Poll Result'
- **C**: '100% Census of Citizen Sentiment'
- **D**: 'Confirmed Bot Consensus Score'

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Communicating exact sample boundaries prevents executives from making broad policy decisions on biased, rate-capped social snapshots (`06-01`, `06-13`).

    - **Why B is incorrect**: Keyword social streams are never calibrated national opinion polls.
    - **Why C is incorrect**: 500 capped posts is not a census.
    - **Why D is incorrect**: API keyword pulls conflate organic and automated traffic.

## 39. `M06-Q039` (GOSI-OBJ-05 | intermediate)

Two investigative workflows compare Gephi and Matplotlib on `Module 06` outputs. When should you avoid Matplotlib/Gephi Y-axis defaults that start bar charts at `y = 480` instead of `y = 0`?

- **A**: When plotting post volume bars over time—truncated non-zero Y-axes make a trivial `485 -> 510` fluctuation look like a 600% crisis explosion (`tool guide`).
- **B**: When exporting `.graphml` XML trees.
- **C**: When hashing SHA-256 checksums.
- **D**: When running Brandes shortest paths.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Charting integrity requires zero-anchored volume bar heights and clear UTC labels (`matplotlib.md`).

    - **Why B is incorrect**: GraphML is topological XML without Y-axis bar plots.
    - **Why C is incorrect**: Hashing does not generate charts.
    - **Why D is incorrect**: Brandes operates on unweighted/weighted hop counts.

## 40. `M06-Q040` (GOSI-OBJ-02 | intermediate)

Why does OSINT-ATLAS forbid building a 'mock bot-swam script to test how fast Twitter/Mastodon bans accounts' inside training modules?

- **A**: Deploying automated inauthentic personas on real platforms causes real ecosystem harm, breaches terms of service, and is unnecessary when offline synthetic generators (`osint-soc-gen`) teach detection safely.
- **B**: Python cannot schedule loops faster than 1 Hz.
- **C**: Fake accounts break local UTF-8 CSV readers.
- **D**: JSON forbids `account_id` strings.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Defensive SOCMINT teaches observation, verification, and synthesis safely via offline models—never deploying deceptive accounts or harassment automation.

    - **Why B is incorrect**: Technical constraints are irrelevant; ethics and platform harm prohibitions govern scope.
    - **Why C is incorrect**: Formatting has nothing to do with platform abuse rules.
    - **Why D is incorrect**: JSON accepts arbitrary strings cleanly.

## 41. `M06-Q041` (GOSI-OBJ-05 | advanced)

In the 5-node bridge graph (`u1-A`, `u2-A`, `u1-u2`, `A-B`, `B-C`), why does `A` obtain higher unnormalized betweenness (`4.0`) than `B` (`3.0`) while `B` mediates all paths touching `C`?

- **A**: `A` lies on 4 distinct shortest paths `(u1,B), (u1,C), (u2,B), (u2,C)`, whereas `B` mediates 3 paths `(u1,C), (u2,C), (A,C)`—demonstrating why exact Brandes counting beats visual intuition!
- **B**: `A` has out-degree 0.
- **C**: Because `u1` and `u2` are disconnected.
- **D**: Betweenness ignores paths of length 3.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Exact pair enumeration verifies `C_B(A) = 4.0` vs `C_B(B) = 3.0`, reinforcing manual graph math verification (`06-05`).

    - **Why B is incorrect**: `A` has degree 3 in that undirected triangle-tail example.
    - **Why C is incorrect**: `u1` and `u2` connect directly to each other and to `A`.
    - **Why D is incorrect**: Betweenness sums shortest paths of every length across all reachable pairs.

## 42. `M06-Q042` (GOSI-OBJ-03 | advanced)

A 60-minute `osint-temporal` scan reports `burst_bins = 0` (`z < 2.5`), yet switching strictly to `--bin-minutes 15` reveals three sharp spikes reaching `z = 4.8`! What caused this difference?

- **A**: A tight 45-second coordinated burst firing inside one quarter-hour gets diluted by 45 quiet minutes inside a coarse 60-minute bin—multi-resolution windowing exposes micro-bursts.
- **B**: 60-minute mode drops half the JSON records.
- **C**: `15`-minute bins multiply timestamps by 4.
- **D**: Standard deviation doubles when bin width shrinks.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Coarse binning washes out intense short-lived bursts against idle surrounding minutes (`LAB-06-02`), making multi-scale window inspection vital.

    - **Why B is incorrect**: All posts are counted across all resolutions.
    - **Why C is incorrect**: Timestamps remain unchanged; only floor aggregation boundaries narrow.
    - **Why D is incorrect**: Narrow empty quiet bins actually reduce per-bin mean while raising peak contrast.

## 43. `M06-Q043` (GOSI-OBJ-05 | advanced)

An `osint-graph` analysis yields `modularity_q = 0.57` with `community_count = 4`. However, manually inspecting Community 2 shows half the nodes never posted the same hashtag and were only grouped because an algorithm resolution heuristic merged small adjacent pairs. What should you do?

- **A**: Validate community membership semantically (`shared narratives, hashtags, domains`) rather than assuming every algorithmic community ID represents an active ideological coalition.
- **B**: Report '4 Confirmed Secret Factions' in the executive summary.
- **C**: Delete `edges.json` rows outside Community 0.
- **D**: Force modularity Q = 1.0 manually.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Community detection (`modularity`, `label propagation`) suffers resolution limits and partition variance; semantic verification confirms real cohesion (`06-05`).

    - **Why B is incorrect**: Over-interpreting stochastic modularity splits creates false organizational labels.
    - **Why C is incorrect**: Dropping edges biases global graph statistics.
    - **Why D is incorrect**: Modularity is an observed measurement bound cleanly by edge structure.

## 44. `M06-Q044` (GOSI-OBJ-05 | advanced)

Compare two hashtags in `LAB-06-04`: Tag X has `account_creation_span_days = 1.4` and `text_diversity_ratio = 0.04`, while Tag Y has `account_creation_span_days = 2050.0` and `text_diversity_ratio = 0.42`. Both fired synchronous 60-second bursts. What is the defensible synthesis?

- **A**: Tag X shows multi-axis convergence (`batch-created cohort + near-identical copypasta + burst`), whereas Tag Y matches organic synchronized response by seasoned accounts.
- **B**: Tag Y is more suspicious because diversity > 0.40 indicates GPT paraphrasing.
- **C**: Tag X is proven innocent because diversity < 0.05.
- **D**: Both hashtags must belong to one operator.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Triangulating creation-cohort anomalies alongside low phrasing diversity and burst synchronization cleanly isolates suspicious convergence without flagging Tag Y commuters.

    - **Why B is incorrect**: Multi-year natural diversity argues against simple copy-paste bots (though AI paraphrasing still requires narrative/provenance checks!).
    - **Why C is incorrect**: Near-zero phrasing diversity across synchronous brand-new accounts indicates scripted amplification, not organic diversity.
    - **Why D is incorrect**: Converging and diverging indicators sharply separate X and Y.

## 45. `M06-Q045` (GOSI-OBJ-03 | advanced)

In `osint-narrative`, why does clustering documents via an inverted index over each post's top-4 weighted TF-IDF terms beat naive pairwise `N x N` cosine loops across 10,000+ posts?

- **A**: High-cosine pairs (`>= 0.85`) nearly always share top discriminative TF-IDF terms; inverted posting lookups cut `50M` comparisons down to small candidate sets cleanly on 4–8 GB RAM.
- **B**: Inverted indexes compute Levenshtein edit distance automatically.
- **C**: Cosine similarity requires quadratic space without an inverted index.
- **D**: Top-4 terms replace the need to normalize vectors.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Inverted-posting blocking plays the exact same scalability role in text template deduplication (`O(N * bucket)`) as blocking keys play in entity resolution!

    - **Why B is incorrect**: Inverted lists index tokens/bigrams for cosine dot products, not character edits.
    - **Why C is incorrect**: Pairwise scanning needs $O(N^2)$ *time*; space can remain $O(N)$ sparse vectors.
    - **Why D is incorrect**: L2 vector normalization remains essential to make lengths invariant.

## 46. `M06-Q046` (GOSI-OBJ-05 | advanced)

Suppose an operator upgrades a coordinated campaign from literal copypasta (`cosine = 0.96`) to LLM-paraphrased variants on every post (`cosine = 0.35`). Which non-textual indicators still surface the coordination?

- **A**: Shared creation cohorts, sub-60s temporal burst alignment, closed-loop internal repost reciprocity, and common landing-domain/tracker reuse (`06-10`, `06-12`).
- **B**: Character-count equality alone.
- **C**: Deleting TF-IDF stopwords.
- **D**: Running VADER on English hashtags.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    LLM paraphrasing defeats pure string cosine matching, making multi-modal convergence across Actor cohorts, Timing locks, Graph reciprocity, and Infrastructure links decisive.

    - **Why B is incorrect**: Paraphrased posts naturally vary in character length.
    - **Why C is incorrect**: Stopword tweaks cannot overcome full lexical rewrites.
    - **Why D is incorrect**: Sentiment lexicons cannot measure underlying coordination.

## 47. `M06-Q047` (GOSI-OBJ-05 | advanced)

Reviewing `osint-temporal` output: `baseline_mean = 13.8`, `baseline_std = 28.4`, `max_bin_count = 160` (`z = 5.15`). Why can `baseline_std` grow so large (`> 2x` mean) in social datasets, masking smaller secondary spikes?

- **A**: Extreme viral spikes inflate parametric `mean` and `std` heavily; pairing z-scores with robust **Median + MAD** thresholds prevents giant spikes from blinding medium bursts.
- **B**: UTC conversion inverted negative numbers.
- **C**: Python's `pstdev` doubles variance above 1,000 posts.
- **D**: Timestamps lacked milliseconds.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Heavy-tailed social spikes violate normality assumptions, motivating median-based robust statistics alongside standard z-scores (`06-06`).

    - **Why B is incorrect**: Counts per bin are always >= 0.
    - **Why C is incorrect**: `statistics.pstdev` calculates exact population standard deviation.
    - **Why D is incorrect**: Millisecond precision does not affect 60-min count variance.

## 48. `M06-Q048` (GOSI-OBJ-05 | advanced)

In `score_lexicon_sentiment`, why did `'The audit is not great today'` correctly return `negative`, whereas naive positive-word counting would fail?

- **A**: A preceding negation window tracks `'not'` and inverts the polarity of `'great'` cleanly.
- **B**: 'Audit' has a `-5.0` score.
- **C**: TF-IDF dropped 'great'.
- **D**: Bigram hashing removed 'not'.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Retaining negation particles and inverting adjacent lexical valence prevents false positive classification of negated praise.

    - **Why B is incorrect**: 'Audit' is neutral outside the lexicon.
    - **Why C is incorrect**: Sentiment operates on sequentially ordered words, not filtered TF-IDF bags.
    - **Why D is incorrect**: Negation preservation explicitly keeps 'not'.

## 49. `M06-Q049` (GOSI-OBJ-01 | advanced)

Examine a `verification-verdict.json` from `LAB-06-05`: 35 viral accounts posted identical panic claims, `origin_chain` ends at `POST-0000001`, `independent_witness_count = 1`, and the image SHA-256 matches a `2019` municipal bulletin. Which confidence and action apply?

- **A**: High Confidence falsification of the current bridge-collapse claim (circular reporting + miscaptioned 2019 photo); recommend transparent public correction citing the 2019 bulletin and live status.
- **B**: Low Confidence because 35 accounts outvote 1 municipal sensor.
- **C**: Inconclusive until Gephi renders ForceAtlas2.
- **D**: Moderate Confidence the bridge collapsed both in 2019 and 2026.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Falsifying evidence via exact archival SHA-256 provenance plus live telemetry settles factual validity decisively regardless of viral echo counts.

    - **Why B is incorrect**: All 35 shares collapse to one secondary/origin trace (`N = 1`), carrying zero independent weight.
    - **Why C is incorrect**: Force-directed visual layouts cannot verify image dates.
    - **Why D is incorrect**: The 2019 bulletin documents scheduled maintenance, not a collapse.

## 50. `M06-Q050` (GOSI-OBJ-05 | advanced)

Which quality-gate sequence best prevents false accusations in an end-to-end SOCMINT pipeline before publishing an advisory?

- **A**: Normalize UTC -> preserve typed directed edges -> triangulate graph + timing + cohort + text -> test organic alternatives & sarcasm -> verify `t_0` provenance -> redact bystanders & report calibrated uncertainty.
- **B**: Run VADER + PageRank -> label top-10 accounts malicious -> export ForceAtlas2 screenshot -> publish directly.
- **C**: Run an AI-text detector -> block all `< 30 day` accounts -> delete raw JSON.
- **D**: Query private user profiles via borrowed cookies -> paste results into a public chatbot.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Every technical step supports—rather than replaces—structured verification, alternative-hypothesis testing, evidence integrity, and data minimization (`06-13`).

    - **Why B is incorrect**: Top PageRank nodes are often legitimate news desks or bridges (`06-05`).
    - **Why C is incorrect**: Deleting raw JSON destroys chain of custody, and age/AI heuristics yield severe FPs.
    - **Why D is incorrect**: Authenticated scraping evasion and external LLM uploads breach core OSINT-ATLAS ethics.

