# Module 05 — Identity Resolution & Attribution Cheat Sheet

## 1. Selector Reliability vs. Mutable Attributes

| Selector / Attribute | Mutability | Uniqueness | Common Failure Mode |
|---|---|---|---|
| Email + Verified Domain (`@org.example`) | Low–Med | High | Spoofed `From:` header without SPF/DKIM/DMARC check |
| E.164 Phone Number | Medium | High (at a point in time) | Carrier number recycling after churn; VoIP resale |
| Username (`handle`) | Low–Med | Low–Med globally | Cross-site collision by unrelated users; squatting |
| Full Name (`Alex Mercer`) | Low | Very Low | Name collision across thousands of distinct individuals |
| Bio / Role / City | High | Low | Copied impersonation profiles; outdated titles |

## 2. String Similarity Quick Formulas

- **Levenshtein Normalized Similarity**: $1 - \frac{d_{\text{lev}}(a, b)}{\max(|a|, |b|)}$
- **Token Jaccard**: $\frac{|T(a) \cap T(b)|}{|T(a) \cup T(b)|}$ (order-invariant; immune to `Mercer, Alex` vs `Alex Mercer`)
- **Jaro-Winkler**: Upweights common prefix length $l \le 4$ with scaling factor $p = 0.1$: $JW = J + l \cdot p \cdot (1 - J)$

## 3. Evaluation Metrics Against Ground Truth

$$\text{Precision} = \frac{TP}{TP + FP}, \qquad \text{Recall} = \frac{TP}{TP + FN}, \qquad F_1 = \frac{2 \cdot \text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$$

- **High FP (Low Precision)**: Over-merging distinct people (dangerous attribution error). Raise threshold or add conflict penalties.
- **High FN (Low Recall)**: Missing real links due to typos/formatting differences. Improve canonicalization or widen blocking keys.

## 4. Authorized HIBP *k*-Anonymity Pattern (`Local processing` / `External network request`)

1. Compute `SHA-1(password)` locally -> uppercase 40 hex chars.
2. Transmit ONLY the first `5` hex characters (`prefix`) to `https://api.pwnedpasswords.com/range/{prefix}`.
3. Receive ~500 matching `35`-char `suffix:count` lines; check locally in memory. Plaintext never leaves the analyst workstation.
