# Module 05 — Glossary

- **Alias Ambiguity**: Uncertainty arising when one string handle is used by multiple actors across platforms or across time.
- **Attribute**: Mutable descriptive property associated with an identity (e.g., display name, bio, city, avatar image).
- **Blocking (Indexing)**: Partitioning candidate record pairs by cheap shared keys (e.g., email domain, first 3 characters of normalized surname) to reduce $O(n^2)$ pairwise comparisons.
- **Confidence Calibration**: Mapping composite evidence scores to explicit analytical probability/confidence language supported by falsifiable checks.
- **Confusion Matrix**: $2 \times 2$ summary of True Positives (TP), False Positives (FP), True Negatives (TN), and False Negatives (FN) evaluating entity resolution against ground truth.
- **Data Minimization**: Collecting, retaining, and reporting only attributes strictly necessary for the authorized Priority Intelligence Requirement (PIR).
- **E.164**: ITU-T standard formatting international telephone numbers (`+[country code][subscriber number]`, max 15 digits).
- **Entity Resolution (Record Linkage)**: Identifying which records across one or more datasets refer to the same underlying real-world or synthetic entity.
- **F1 Score**: Harmonic mean of Precision and Recall: $F_1 = \frac{2 \cdot P \cdot R}{P + R}$.
- **Identity Collision**: Separate entities coincidentally sharing an identifier (common name, popular handle, recycled MSISDN).
- **Identity Selector**: Queryable pivot token (`email`, `username`, `phone`, `domain`, `org_reg_id`) used to locate and correlate digital records.
- **Jaro-Winkler Similarity**: Prefix-weighted string similarity metric bounded in $[0, 1]$, rewarding matching leading characters.
- **k-Anonymity Range Search**: Querying a hash prefix (such as the first 5 hex characters of a SHA-1 digest) so the server returns candidate suffixes without learning the full sensitive input.
- **Levenshtein Edit Distance**: Minimum single-character insertions, deletions, or substitutions required to transform string $a$ into string $b$.
- **Precision**: Fraction of predicted matches that are truly the same entity: $\frac{TP}{TP + FP}$.
- **Recall**: Fraction of true entity pairs successfully recovered by the matcher: $\frac{TP}{TP + FN}$.
- **Sub-addressing (`+` Tagging)**: RFC 5233 email convention (`local+tag@example.org`) delivering to `local@example.org`, often leaking service-specific correlation when reused or poorly normalized.
