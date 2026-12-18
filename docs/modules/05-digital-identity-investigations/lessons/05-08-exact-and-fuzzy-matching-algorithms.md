# Lesson 05-08: Exact and Fuzzy Matching Algorithms

**Lesson ID:** `05-08` | **Estimated Duration:** 85 minutes | **Prerequisites:** `05-07`

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Compute **Levenshtein edit distance** via dynamic programming manually and interpret its normalized similarity score.
2. Calculate **Jaro and Jaro-Winkler similarity** and explain why prefix weighting fits short personal names and handles.
3. Compute **Token Jaccard** and **Token-Sort similarity** for multi-word organization and person names.
4. Select the mathematically appropriate metric per field type (exact for hashes/E.164, Jaro-Winkler for handles/surnames, token sets for company names) and avoid length-bias pitfalls.

---

## 1. Exact Matching vs. Approximate String Matching
Exact equality (`a == b`) achieves zero typographical false positives *after* strict canonicalization and should always remain the first pass for structured identifiers (`SHA-256`, verified `E.164` numbers, `domain` names). However, human-entered OSINT fields suffer typos (`Morgn` vs `Morgan`), abbreviations (`Northwind Civic Auth` vs `Northwind Civic`), and reordered names (`Ellis, Morgan` vs `Morgan Ellis`). Approximate string metrics quantify partial textual agreement in $[0.0, 1.0]$.

---

## 2. Levenshtein Edit Distance & Dynamic Programming
The **Levenshtein distance** $d_{\text{lev}}(a, b)$ is the minimum number of single-character edits (**insertion**, **deletion**, **substitution**) needed to transform string $a$ (length $m$) into string $b$ (length $n$).

### Recurrence Relation
Let $D[i][j]$ be the edit distance between prefixes $a[0..i-1]$ and $b[0..j-1]$:
- $D[i][0] = i$, $D[0][j] = j$
- For $i \ge 1, j \ge 1$:
$$D[i][j] = \min\begin{cases} D[i-1][j] + 1 & \text{(delete)} \\ D[i][j-1] + 1 & \text{(insert)} \\ D[i-1][j-1] + \mathbb{I}(a_{i-1} \ne b_{j-1}) & \text{(substitute / match)} \end{cases}$$

### Manually Worked Example: `"jon"` vs `"john"`
| | `""` | `j` | `o` | `h` | `n` |
|---|---|---|---|---|---|
| `""` | **0** | 1 | 2 | 3 | 4 |
| `j` | 1 | **0** | 1 | 2 | 3 |
| `o` | 2 | 1 | **0** | **1** | 2 |
| `n` | 3 | 2 | 1 | 1 | **1** |

- $d_{\text{lev}}(\text{"jon"}, \text{"john"}) = 1$ (one insertion of `h`).
- Normalized similarity: $S_{\text{lev}} = 1 - \frac{1}{\max(3, 4)} = 0.75$.

*Limitation*: **Word-order sensitivity!** Comparing `"Morgan Ellis"` vs `"Ellis Morgan"` yields huge Levenshtein distance ($d = 10$ on length 12, similarity $\approx 0.17$), falsely looking unrelated!

---

## 3. Jaro and Jaro-Winkler Similarity
Designed specifically for record linkage of **short strings like names and handles**, Jaro counts matching characters within match window $w = \lfloor \frac{\max(|a|, |b|)}{2} \rfloor - 1$ and penalizes character transpositions $t$ (half the number of matched characters in different order):

$$J(a, b) = \begin{cases} 0 & \text{if } m = 0 \\ \frac{1}{3}\left(\frac{m}{|a|} + \frac{m}{|b|} + \frac{m - t}{m}\right) & \text{otherwise} \end{cases}$$

**Jaro-Winkler** amplifies agreement on a common leading prefix of length $l \le 4$ using scaling weight $p = 0.1$:
$$JW(a, b) = J(a, b) + l \cdot p \cdot \bigl(1 - J(a, b)\bigr)$$

### Worked Example: `"ellis"` vs `"eliss"` ($|a|=|b|=5$)
- Window $w = \lfloor 5/2 \rfloor - 1 = 1$.
- Matched characters within distance $\le 1$: `e, l, i, s, s` ($m = 5$), one transposed pair (`l`/`i` order? Here `e l l i s` vs `e l i s s`: positions 0=`e`, 1=`l`, 2=`l` vs `i`, 3=`i` vs `s`... specifically `e`(0), `l`(1), `i`(3->2, $|3-2|=1 \le 1$), `s`(4->3, $|4-3|=1 \le 1$): $m=4$ or with second `l` unmatched $m=4$, transpositions $t=0$).
- $J = \frac{1}{3}(4/5 + 4/5 + 4/4) = \frac{2.6}{3} = 0.867$.
- Common prefix `el` ($l = 2$, $p = 0.1$): $JW = 0.867 + 2(0.1)(1 - 0.867) = 0.893$.

*Strength*: Rewards early prefix agreement cleanly on typos (`alex_dev` vs `alex_dv`) and transpositions (`marhta` vs `martha`).
*Trap*: Gives deceptively high similarity (`~0.83`) to completely different surnames sharing a common 4-letter prefix (`smithson` vs `smithfield`)! Always pair Jaro-Winkler with domain/org/token checks.

---

## 4. Token-Based Similarity (Order-Invariant Metrics)
For multi-word strings (`full_name`, `organization`, `bio`):
1. **Token Jaccard**: Tokenize into normalized alphanumeric sets $T(a), T(b)$ (optionally dropping generic legal stopwords `llc`, `inc`, `ltd`!):
   $$\text{Jaccard}(T_a, T_b) = \frac{|T_a \cap T_b|}{|T_a \cup T_b|}$$
   Comparing `"Ellis, Morgan"` and `"Morgan Ellis"` gives $T_a = T_b = \{\text{morgan}, \text{ellis}\} \implies \text{Jaccard} = 1.0$.
2. **Token-Sort Edit Ratio**: Sort tokens alphabetically (`"ellis morgan"`), join with spaces, then compute Levenshtein/Jaro-Winkler—fixing *both* word reversal AND minor spelling typos simultaneously!

---

## 5. Field-to-Algorithm Selection Matrix

| Field | Recommended Metric | Why Not Another Metric? |
|---|---|---|
| `email_canonical` | **Exact Equality** (with domain split score) | One-character difference (`j.smith1@` vs `j.smith2@`) is usually a *different* person! Fuzzy matching email addresses creates massive FPs! |
| `phone_e164` | **Exact Equality** (or mismatch conflict penalty) | Fuzzy distance `1` on a phone number (`+15550101` vs `+15550102`) connects total strangers! |
| `username` | Normalized exact + Jaro-Winkler / Levenshtein | Prefix weighting detects suffix/delimiter tweaks (`_01`), still must confirm domain/org. |
| `full_name` | Token-Sort Ratio + Jaro-Winkler | Survives `"Last, First"` swaps and middle-initial omissions. |
| `organization` | Stopword-stripped Token Jaccard | Survives `"Harbor Freight LLC"` vs `"Harbor Freight Ltd."`. |

```bash
# Command Type: Local processing
# Compare string metrics across tricky OSINT edge cases in Python
.venv/bin/python -c '
from osint_atlas.entity_resolver import jaro_winkler, levenshtein_similarity, token_jaccard
for a, b in [("jon", "john"), ("Ellis, Morgan", "Morgan Ellis"), ("+15550101", "+15550102")]:
    print(f"{a!r} vs {b!r}: lev={levenshtein_similarity(a,b):.2f}, jw={jaro_winkler(a,b):.2f}, tok={token_jaccard(a,b):.2f}")
'
```

*(Note: Notice our strict rule—fuzziness belongs on human text like names/bios, NEVER on numeric identifiers like E.164 phone numbers or IP addresses!)*

---

## 6. Knowledge Check
1. **Why is using fuzzy Levenshtein similarity ($0.90$) on email local-parts dangerous in OSINT identity linkage?**
   - *Answer*: High string similarity between `alex.chen1@example.org` and `alex.chen2@example.org` reflects sequential namespace assignment to two *different* users or separate accounts; fuzzy matching numeric/ordinal suffixes produces systemic false positives.
2. **Which similarity family solves `"Harbor Freight Civic"` vs `"Civic Harbor Freight"` cleanly?**
   - *Answer*: Token-based metrics (Token Jaccard or Token-Sort Ratio), because tokenization eliminates word-ordering dependence.

---

## 7. Key Takeaways & References
- Match the algorithm to the semantics of the field: **Exact** for rigid IDs/E.164/emails, **Token-Sort/Jaccard** for multi-word names & orgs, **Jaro-Winkler** for short handles/typos.
- Understand why short common prefixes inflate Jaro-Winkler scores on unrelated words.

**References:**
- `M05-REF-06`: RapidFuzz String Similarity Documentation (https://rapidfuzz.github.io/RapidFuzz/)

**Next Recommended Lesson:** [05-09: Identity Collisions and False Attribution](05-09-identity-collisions-and-false-attribution.md)
