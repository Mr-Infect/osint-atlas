# Lesson 05-07: Entity Resolution and Record Linkage

**Lesson ID:** `05-07` | **Estimated Duration:** 90 minutes | **Prerequisites:** `05-02`, `05-06`, Module 04 (`04-10`, `04-11`)

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Define **entity resolution** (deduplication + cross-source record linkage) formally and explain why naive $O(n^2)$ pairwise comparison fails at scale.
2. Architect a 4-stage resolution pipeline: **Canonicalization -> Blocking -> Pairwise Similarity Scoring -> Clustering/Adjudication**.
3. Formulate **Fellegi-Sunter-inspired probabilistic feature weights** and asymmetric **conflict penalties**.
4. Evaluate linkage pipelines objectively using **True/False Positives & Negatives**, **Precision**, **Recall**, and **F1 Score**.

---

## 1. The Computational Challenge: Why $O(n^2)$ Fails
Suppose Module 04 produces `100,000` synthetic records across three registries. Comparing every record pair directly requires:
$$\binom{n}{2} = \frac{100{,}000 \times 99{,}999}{2} \approx 5 \times 10^9 \text{ comparisons}$$
At even 10 microseconds per fuzzy string check, a single naive script consumes **14+ hours of CPU** and overflows memory! Moreover, 99.999% of those 5 billion pairs share zero plausible similarity (`Alice Chen` in Seattle vs `Tomasz Kowalski` in Gdansk).

---

## 2. Four-Stage Entity Resolution Architecture

### Stage 1: Canonicalization (Deterministic Cleaning)
Normalize noisy strings consistently across *every* data source before touching any similarity math:
- Unicode **NFKC** normalization + whitespace collapsing + lowercase folding.
- Strip honorifics/suffixes carefully (`Dr.`, `Jr.`, `Inc.`, `LLC`) into a separate token or normalized column.
- Canonicalize selectors: E.164 phone digits (`+1555...`), domain Punycode + lowercase, email local-part `+tag` stripped into `email_canonical`.

### Stage 2: Blocking (Candidate Generation)
**Blocking** partitions records into small buckets sharing a cheap, exact **blocking key**. Only records landing inside at least one shared bucket undergo expensive pairwise similarity comparisons!

```
  100,000 Records
     |--> Block Key A: normalized_email_canonical   (exact high-precision matches)
     |--> Block Key B: handle_alnum_prefix[:5]      (captures minor suffix/delimiter edits)
     |--> Block Key C: surname_soundex_or_prefix[:4] + org_stem
     |
     v
  Union of Candidate Pairs (~250k pairs instead of 5,000,000,000!)
```

*Trade-off*: Too strict a blocking key drops true matches (**lowers Recall**); too broad a blocking key (`first_letter_of_name`) produces huge blocks that stay slow (**Candidate Explosion**). **Multi-pass disjunctive blocking** (comparing pairs sharing *any* of 2–3 complementary keys) keeps recall high while bounding runtime cleanly.

### Stage 3: Weighted Feature Scoring (Probabilistic Record Linkage)
In classical **Fellegi-Sunter record linkage** (1969), each field $i$ contributes a log-likelihood weight depending on:
- $m_i = P(\text{field agrees} \mid \text{True Match})$ (how reliable the field is when same entity)
- $u_i = P(\text{field agrees} \mid \text{Non-Match})$ (chance coincidence rate—high for `city=London`, near zero for exact PGP fingerprint!)

Weight when field agrees: $w_i^+ = \log_2 \frac{m_i}{u_i}$. Weight when field strongly disagrees: $w_i^- = \log_2 \frac{1 - m_i}{1 - u_i}$.

Notice the crucial insight: **Disagreement must penalize pairs (`w_i^- < 0`), not just add 0!** Two records with identical `full_name` (`Alex Rivera`) + identical `handle_stem`, yet *completely different verified birth dates or non-overlapping corporate email domains*, must receive a negative conflict adjustment rather than drifting above threshold.

### Stage 4: Three-Zone Decision & Connected-Component Caution
Instead of a single fragile cliff (`score >= 0.70`), Fellegi-Sunter uses **two thresholds** $(\tau_{\text{lower}}, \tau_{\text{upper}})$:
- $S \ge \tau_{\text{upper}}$: **Candidate Auto-Link** (subject to verification/conflict audit).
- $\tau_{\text{lower}} \le S < \tau_{\text{upper}}$: **Clerical Review Band** (mandatory human adjudication!).
- $S < \tau_{\text{lower}}$: **Non-Match**.

> **Transitivity Hazard:** If automated clustering links `A <-> B` (weight 0.86) and `B <-> C` (weight 0.86) blindly via connected components, `A` and `C` get merged even if `A` and `C` directly contradict each other! Always run **cluster coherence checks** on linked components.

---

## 3. Measuring Matcher Performance Against Ground Truth
In OSINT-ATLAS, synthetic datasets include ground-truth cluster labels (`true_entity_id`) so you can compute real **pair-level confusion metrics**:
- **TP**: True entity pair predicted linked.
- **FP**: Distinct entities erroneously linked (**worst attribution risk!**).
- **FN**: True entity pair missed by blocker or scorer.
- **TN**: Distinct entities left unlinked.

$$\text{Precision} = \frac{TP}{TP + FP}, \qquad \text{Recall} = \frac{TP}{TP + FN}, \qquad F_1 = \frac{2 \cdot P \cdot R}{P + R}$$

```bash
# Command Type: Local processing (runs on synthetic Module 05 dataset)
# Resolve synthetic small identities and inspect precision/recall locally
.venv/bin/osint-resolve \
  05-digital-identity-investigations/datasets/synthetic-identities-small/identities.csv \
  --threshold 0.72 \
  -o /tmp/m05-links.json
```
*(We will build `osint-resolve` and `osint-eval-linkage` and verify their exact CLI execution in Step 2–3!)*

---

## 4. Knowledge Check
1. **Why is multi-pass blocking superior to a single strict blocking key (e.g., `exact_email`)?**
   - *Answer*: If a user changed email addresses (`work` vs `personal`), a single exact-email block would have $0\%$ recall on that cross-source pair; multi-pass keys (`handle_stem` + `name_prefix+org`) catch candidate links across complementary fields while keeping runtime $O(N \cdot b)$ small.
2. **In an intelligence attribution investigation, should you tune for higher Precision or blindly maximize Recall?**
   - *Answer*: High **Precision** is paramount for automated linking (avoiding false attribution of an innocent party); lower-confidence matches should be routed into the **Clerical Review Band**, never auto-attributed.

---

## 5. Key Takeaways & References
- Canonicalize -> Block -> Score (agreement + conflict penalties) -> Three-zone adjudication (`Link` / `Review` / `Separate`).
- Never skip conflict penalties or transitive-closure audits.
- Measure every heuristic change against synthetic ground-truth Precision, Recall, and F1.

**References:**
- `M05-REF-12`: Fellegi & Sunter (1969), *A Theory for Record Linkage* (https://www.tandfonline.com/doi/abs/10.1080/01621459.1969.10501049)

**Next Recommended Lesson:** [05-08: Exact and Fuzzy Matching Algorithms](05-08-exact-and-fuzzy-matching-algorithms.md)
