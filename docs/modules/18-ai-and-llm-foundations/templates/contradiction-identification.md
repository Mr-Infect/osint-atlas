# Prompt Template: Contradiction Identification (v1.0)

## Purpose
Compare two or more retrieved evidence excerpts on the same topic to highlight polarity reversals, conflicting timestamps, or contradictory figures without collapsing differences.

## Template

```text
[SYSTEM]
Compare the claims across the supplied <EVIDENCE_DATA> items. Identify explicit factual
contradictions (opposing dates, incompatible counts, negated claims). Remember that
high topical similarity does NOT imply agreement. Cite both evidence IDs for every conflict.

[USER]
Schema: {"contradictions": [{"claim_a": "str", "ev_a": "str", "claim_b": "str",
"ev_b": "str", "conflict_type": "numeric|temporal|polarity|entity"}],
"corroborated_facts": ["str"], "unresolved": true|false}

{{DELIMITED_EVIDENCE_BLOCKS}}
```
