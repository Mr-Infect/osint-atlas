# Chapter 12-06: Analysis of Competing Hypotheses (ACH)

- **Alignment**: `GOSI-OBJ-01` | **Execution Mode**: `Local processing` (pure-Python stdlib analytical engines)

![Architecture Diagram](../assets/ach-workflow.svg)



Unlike intuitive verification (counting evidence *for* your favorite suspect), Heuer's **12-step ACH protocol** selects the hypothesis with the **FEWEST critical inconsistencies** against diagnostic evidence:

1. Define the precise analytical question & scope.
2. List ALL mutually exclusive plausible hypotheses (always include a **Deception / Hoax / Recycled Data** hypothesis!).
3. Register evidence items with source reliability and **dependency group tags** (so duplicated echoes count once!).
4. Rate every `(Evidence, Hypothesis)` cell row-wise: `CC` (Strongly Consistent), `C` (Consistent), `N` (Neutral/Non-diagnostic), `I` (Inconsistent), `II` (Strongly Inconsistent).
5. Discard zero-diagnostic rows (`all N or all C` across every column).
6. Sum weighted inconsistency penalties (`osint-ach`) and perform **leave-one-out sensitivity checks** to expose whether a single shaky rumor drives the winning rank!

### Critical Safeguard
`osint-ach` scores measure **disconfirming inconsistency penalty totals**—they are **NOT mathematically calibrated posterior probabilities** (`e.g., 87% likely`). Execute `.venv/bin/osint-ach matrix.json --markdown out.md` (`Local processing`).

## Authoritative References
- [Module 12 Sources](../references/SOURCES.md)
