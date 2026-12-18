# CS-14-08: Executive Error Driven by Uncited Analytical Conclusion

- **Alignment**: `GOSI-OBJ-01` | **Scenario Type**: Synthetic Pedagogical Case Study

## 1. Background, Requirements & Scope
A board briefing skipped citation audits and relied on uncited assertions. Enforcing `osint-report-gen validate_report_citations` + ICD 203 confidence prevented recurrence.

## 2. Evidence & Analytical Methodology
Analysts ingested immutable evidence into CAS (`osint-cas`), cross-checked provenance (`osint-source-eval`), tested alternative explanations (`osint-ach`), and validated citations (`osint-report-gen`).

## 3. Alternative Explanations, Confidence & Limitations
Primary alternative explanations (coincidence, shared commercial hosting, benign administrative changes) are graded explicitly alongside collection blind spots (`Admiralty C3–D4`, `Moderate/Low Confidence`).

## 4. Lessons Learned & References
Never conflate volume of echoes, structural graph centrality, or unverified schema hits with proof. See [Module 14 Sources](../references/SOURCES.md).
