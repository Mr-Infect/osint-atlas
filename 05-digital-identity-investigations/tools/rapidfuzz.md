# Tool Guide: RapidFuzz

- **Official Documentation:** https://rapidfuzz.github.io/RapidFuzz/
- **Repository / License:** https://github.com/maxbachmann/RapidFuzz (MIT License)
- **Maintenance Status:** Actively maintained (Last verified: `2026-12-17`)
- **Supported OS:** Linux, Windows, macOS (Python package with fast C++ bindings + pure Python stdlib parity in `osint-resolve`)
- **Associated Module & Labs:** Module 05 (`05-07`, `05-08`), `LAB-05-02`

## 1. Purpose & Architecture
**RapidFuzz** provides high-speed fuzzy string matching (written in C++ with SIMD optimizations, ~10–100x faster than legacy pure-Python `fuzzywuzzy` and permissive MIT-licensed instead of GPL). It implements Levenshtein, Indel/normalized ratio, Damerau-Levenshtein, Jaro, Jaro-Winkler, and token-order wrappers (`token_sort_ratio`, `token_set_ratio`, `WRatio`).

## 2. Core Functions & Output Interpretation (`Local processing`)
*(Shown using `osint_atlas.entity_resolver` stdlib equivalents so every student can execute identically offline, alongside equivalent RapidFuzz API calls:)*

```python
# Equivalent RapidFuzz API vs OSINT-ATLAS offline core:
# from rapidfuzz import fuzz, distance
# fuzz.ratio("jon", "john") -> 85.71  (Indel ratio, 0..100 scale!)
# distance.JaroWinkler.normalized_similarity("ellis", "eliss") -> 0.893 (0..1 scale)
# fuzz.token_sort_ratio("Ellis, Morgan", "Morgan Ellis") -> 100.0
```

| RapidFuzz Call | Normalization / Behavior | Best OSINT Identity Field |
|---|---|---|
| `fuzz.ratio(a, b)` | Indel similarity in `[0, 100]` | Typos in single-token handles |
| `distance.Levenshtein.normalized_similarity(a, b)` | $1 - \frac{d_{\text{lev}}}{\max(|a|,|b|)}$ in `[0, 1]` | Short identifier spelling distance |
| `distance.JaroWinkler.similarity(a, b)` | Prefix-boosted similarity in `[0, 1]` | Surnames, short handles (`<= 20` chars) |
| `fuzz.token_sort_ratio(a, b)` | Lowercase/tokenizes, sorts words alphabetically, then diffs | `"Last, First"` vs `"First Last"` names |
| `fuzz.token_set_ratio(a, b)` | Computes intersection vs remainders; ignores duplicate/extra tokens | Warning: overly permissive on noisy bios (`"Inc"`, `"Tech"`)! |

## 3. Common Mistakes & Limitations
- **Scale Mismatch**: `fuzz.*` returns `0..100`, while `distance.*.similarity` returns `0.0..1.0`—mixing scales inside weighted sums silently weights `fuzz` 100x too strongly!
- **`token_set_ratio` Trap**: Comparing `"Northwind Civic"` against `"Northwind Civic Fraud Detection Holding Group International"` yields `100.0` in pure `token_set_ratio` because the intersection matches the shorter string completely! Use `token_jaccard` (`osint-resolve`) or penalize large token-count discrepancies.
- **When NOT to use RapidFuzz**: Never fuzzy-match email local-parts with numeric suffixes, IP addresses, cryptographic hashes, or E.164 phone numbers.
