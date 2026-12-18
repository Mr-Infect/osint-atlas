# CS-14-03: Corporate Entity Resolution Across Similar Namesakes

- **Alignment**: `GOSI-OBJ-06` | **Scenario Type**: Synthetic Pedagogical Case Study

## 1. Background, Requirements & Scope
`Apex Harbor Holdings` in two jurisdictions shared substrings with a watchlist entity. Checking jurisdiction + registration IDs (`osint-resolve` + `osint-corp-dd`) cleared the benign collision.

## 2. Evidence & Analytical Methodology
Analysts ingested immutable evidence into CAS (`osint-cas`), cross-checked provenance (`osint-source-eval`), tested alternative explanations (`osint-ach`), and validated citations (`osint-report-gen`).

## 3. Alternative Explanations, Confidence & Limitations
Primary alternative explanations (coincidence, shared commercial hosting, benign administrative changes) are graded explicitly alongside collection blind spots (`Admiralty C3–D4`, `Moderate/Low Confidence`).

## 4. Lessons Learned & References
Never conflate volume of echoes, structural graph centrality, or unverified schema hits with proof. See [Module 14 Sources](../references/SOURCES.md).
