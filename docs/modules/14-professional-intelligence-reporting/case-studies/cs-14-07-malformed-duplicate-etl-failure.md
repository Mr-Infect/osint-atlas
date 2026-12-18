# CS-14-07: Intelligence Pipeline Failure from Malformed Data

- **Alignment**: `GOSI-OBJ-03` | **Scenario Type**: Synthetic Pedagogical Case Study

## 1. Background, Requirements & Scope
Unvalidated `'01/02/2026'` ambiguous dates & silent duplicate ingestion broke dashboards until `osint-schema-check` DLQ & `osint-run-pipeline` deduplication deployed.

## 2. Evidence & Analytical Methodology
Analysts ingested immutable evidence into CAS (`osint-cas`), cross-checked provenance (`osint-source-eval`), tested alternative explanations (`osint-ach`), and validated citations (`osint-report-gen`).

## 3. Alternative Explanations, Confidence & Limitations
Primary alternative explanations (coincidence, shared commercial hosting, benign administrative changes) are graded explicitly alongside collection blind spots (`Admiralty C3–D4`, `Moderate/Low Confidence`).

## 4. Lessons Learned & References
Never conflate volume of echoes, structural graph centrality, or unverified schema hits with proof. See [Module 14 Sources](../references/SOURCES.md).
