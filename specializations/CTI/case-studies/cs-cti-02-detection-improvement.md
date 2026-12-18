# CS-CTI-02: Converting Post-Intrusion CTI TTPs Into High-Precision Sigma Detections (Fictional Scenario)

## 1. Background
Static domain blocklists missed rotated staging URLs during a synthetic tabletop exercise.

## 2. Intelligence Requirements
Establish primary evidence provenance and test competing hypotheses objectively.

## 3. Scope
Strictly synthetic / public simulation records with zero live intrusive collection.

## 4. Evidence
Case-scoped SHA-256 records (`EV-*`) preserved inside `IntelligenceDatabase`.

## 5. Technical Methodology
Executed the unified 19-step lifecycle from `METHODOLOGY.md`.

## 6. Tool Selection
Selected offline pure-Python OSINT-ATLAS utilities and Workbench workspace tools.

## 7. Analytical Reasoning
Mapping parent-child process spawns and encoded script flags via `cti_match_sigma_and_score` recovered 100% detection across synthetic endpoint logs with zero benign baseline hits.

## 8. Alternative Explanations
Legitimate administrative scripts triggering naïve keyword rules without parent-process scoping.

## 9. Findings
Observed artifacts verified against primary source origin without overclaiming.

## 10. Confidence
Moderate to High strictly within documented bounded evidence; residual uncertainty noted explicitly.

## 11. Limitations
Simulated timeline density and anonymized identifiers limit external generalizability.

## 12. Recommendations
Enforce multi-source independence checks and human review prior to downstream action.

## 13. Lessons Learned
Never equate heuristic indicator similarity or unverified third-party claims with conclusive proof.

## 14. Authoritative References
- MITRE ATT&CK & MITRE D3FEND — https://attack.mitre.org/ & https://d3fend.mitre.org/
- OASIS STIX 2.1 & TAXII 2.1 Standards — https://docs.oasis-open.org/cti/stix/v2.1/
- MISP & OpenCTI Official Docs — https://www.misp-project.org/ & https://docs.opencti.io/
- CISA KEV Catalog & FIRST EPSS — https://www.cisa.gov/known-exploited-vulnerabilities-catalog & https://www.first.org/epss/
- Sigma Detection Format & Caltagirone et al. Diamond Model — https://sigmahq.io/
