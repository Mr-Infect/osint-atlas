# Chapter 12-08: Entity Resolution and Reversible Record Linkage

- **Alignment**: `GOSI-OBJ-04` | **Execution Mode**: `Local processing` (pure-Python stdlib analytical engines)

![Architecture Diagram](../assets/entity-resolution-pipeline.svg)



OSINT joins noisy fragmented records (`Acme Holdings LLC` vs `ACME LOGISTICS LTD`) across registries and cyber telemetry via deterministic canonicalization, multi-pass **blocking** (`O(n log n)` avoiding quadratic `O(n^2)` blowups), string similarity (`Levenshtein`, `Jaro-Winkler`, `Token Jaccard`), and **asymmetric conflict penalties** (different jurisdictions, incompatible creation/birth years, distinct org domains).

Reusing `.venv/bin/osint-resolve` + `.venv/bin/osint-eval-linkage` preserves **three-zone adjudication** (`candidate_match`, `human_review`, `rejected`) and explicit **audit histories**, ensuring reversible merges under human approval and preventing entity-resolution errors against private individuals.

## Authoritative References
- [Module 12 Sources](../references/SOURCES.md)
