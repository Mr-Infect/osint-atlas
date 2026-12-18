# Lesson 05-12: Confidence Scoring and Evidence Correlation

**Lesson ID:** `05-12` | **Estimated Duration:** 75 minutes | **Prerequisites:** `05-07`, `05-08`, `05-09`

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Convert raw similarity metrics into **explainable composite confidence scores** with explicit per-feature breakdown and conflict penalties.
2. Distinguish **algorithmic similarity (`0.84`)** from **intelligence confidence (`Moderate` / `High`)** calibrated via Admiralty grading and evidence independence.
3. Interpret **precision-recall curves** and threshold sensitivity ($\tau$) to control attribution false positives.
4. Present uncertainty transparently in analytical findings without hiding contradictory facts.

---

## 1. Similarity Score $\ne$ Truth Probability
New analysts frequently mistake a fuzzy matcher's numeric output (`score = 0.87`) for an `87%` statistical probability that two people are identical! It is **not** a calibrated probability—it is merely a deterministic weighted sum (or heuristic index) conditioned on your arbitrary feature weights and non-random sample population!

To prevent black-box scoring errors, every OSINT-ATLAS entity-resolution tool must emit **explainable feature contributions**:

```json
{
  "pair": ["REC-0014", "REC-0089"],
  "composite_score": 0.79,
  "decision_band": "clerical_review",
  "feature_breakdown": {
    "email_domain_exact": 0.00,
    "username_jw": 0.28,
    "full_name_token_sort": 0.30,
    "org_jaccard": 0.21,
    "conflict_penalty": -0.10
  },
  "conflicts": ["created_year_gap=7yr", "distinct_email_domains"],
  "explanation": "Name and handle match strongly, but distinct verified email domains and 7-year registration gap trigger clerical review."
}
```

Notice why `explanation` + `conflict_penalty` protect analysts: an opaque `0.79` encourages rubber-stamping; an itemized breakdown forces you to look straight at `"distinct_email_domains"`.

---

## 2. Composite Scoring Formula & Threshold Calibration
Suppose an organization configures field weights $\sum w_i = 1.0$:
$$S(r_a, r_b) = \max\Bigl(0,\; \sum_{i} w_i \cdot \text{sim}_i(r_a, r_b) - P_{\text{conflict}}(r_a, r_b)\Bigr)$$

### Tuning $\tau$ Using Confusion Matrices
Suppose on a `1,000`-pair synthetic validation set containing `120` true entity links, changing threshold $\tau$ shifts error rates:

| Threshold $\tau$ | TP | FP | FN | Precision $\frac{TP}{TP+FP}$ | Recall $\frac{TP}{TP+FN}$ | $F_1$ | Operational Fit |
|---|---|---|---|---|---|---|---|
| `0.55` | 116 | 94 | 4 | `55.2%` | `96.7%` | `0.703` | Broad exploratory triage ONLY (nearly half of links are wrong!) |
| `0.72` | 108 | 12 | 12 | `90.0%` | `90.0%` | `0.900` | Balanced clerical-review threshold |
| `0.86` | 84 | 1 | 36 | `98.8%` | `70.0%` | `0.820` | Strict high-precision attribution baseline |

**Core Investigative Principle:** High-consequence attribution (fraud accusation, legal referral, threat attribution) demands operating on the high-precision end (`~0.86+` *plus* mandatory human verification of independent anchors), while `0.65–0.85` feeds human **clerical review** rather than automated conclusions.

---

## 3. Mapping Technical Scores to Intelligence Confidence Language
| Analytical Confidence | Evidence Criteria Required |
|---|---|
| **High Confidence** | Multiple independent sources including at least one **Tier 1/2 bidirectional or cryptographic anchor**, zero unresolved factual contradictions, strong ACH rejection of $H_0$/$H_2$. |
| **Moderate Confidence** | Converging cross-source circumstantial selectors (e.g., high-entropy handle + consistent org history + temporal alignment), plausible $H_0$ gaps remain explicitly noted. |
| **Low Confidence / Unverified** | Single weak selector match (`name`, low-entropy `username`), secondary unverified aggregator, or unresolved attribution contradictions. **Never state as established fact.** |

---

## 4. Knowledge Check
1. **Why does reducing threshold $\tau$ from `0.85` to `0.55` typically increase Recall while harming Precision?**
   - *Answer*: Lowering $\tau$ captures more true matches that had noisy typos/partial attributes (raising Recall, lowering FN), while simultaneously letting unrelated collisions pass the gate (lowering Precision, raising FP).
2. **If an automated scorer outputs `0.91`, can an analyst report "91% probability the accounts share an owner"?**
   - *Answer*: No. Similarity indices are uncalibrated feature weights, not true posterior probabilities; confidence must reflect independent evidence tiers and ACH falsification.

---

## 5. Key Takeaways & References
- Demand **feature-level explainability** and **explicit conflict penalties** in every linkage output.
- Calibrate thresholds using held-out confusion matrices (`Precision`, `Recall`, `F1`).
- Bridge numeric scores into formal intelligence confidence statements grounded in independence and contradiction checks.

**References:**
- `M05-REF-12`: Fellegi & Sunter (1969) Threshold Theory
- `M05-REF-13`: Berkeley Protocol Ch. 7 (Analysis & Confidence)

**Next Recommended Lesson:** [05-13: Privacy-Preserving Investigation Workflows](05-13-privacy-preserving-investigation-workflows.md)
