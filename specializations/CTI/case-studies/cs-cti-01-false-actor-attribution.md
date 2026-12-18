# CS-CTI-01: False Threat Actor Attribution From Shared VPS & Certificate Reuse (Fictional Scenario)

## 1. Background
Two unrelated simulated incidents observed C2 domains resolving to `198.51.100.77` inside `AS64512` within the same month, prompting an automated feed to tag both as one named APT cluster.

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
Passive DNS timing windows and distinct commercial VPS tenant billing windows proved multi-tenant lease turnover rather than unified operator control.

## 8. Alternative Explanations
1. Separate independent actors renting sequential cheap VPS leases.
2. Shared proxy reseller infrastructure used by multiple clients.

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
