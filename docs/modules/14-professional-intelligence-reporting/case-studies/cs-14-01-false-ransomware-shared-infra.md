# CS-14-01: False Ransomware Attribution from Shared Infrastructure

- **Alignment**: `GOSI-OBJ-05` | **Scenario Type**: Synthetic Pedagogical Case Study

## 1. Background, Requirements & Scope
An analyst merged two ransomware brands via shared `cdn-edge.test` + `T1059`. Filtering commodity supernodes (`osint-dw-actors`) & ACH revealed zero exclusive C2 link (`Confidence: Low`).

## 2. Evidence & Analytical Methodology
Analysts ingested immutable evidence into CAS (`osint-cas`), cross-checked provenance (`osint-source-eval`), tested alternative explanations (`osint-ach`), and validated citations (`osint-report-gen`).

## 3. Alternative Explanations, Confidence & Limitations
Primary alternative explanations (coincidence, shared commercial hosting, benign administrative changes) are graded explicitly alongside collection blind spots (`Admiralty C3–D4`, `Moderate/Low Confidence`).

## 4. Lessons Learned & References
Never conflate volume of echoes, structural graph centrality, or unverified schema hits with proof. See [Module 14 Sources](../references/SOURCES.md).
