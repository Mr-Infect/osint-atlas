# CS-DFIR-02: Unhashed Live SQLite Query Corrupting Custody Digest (Fictional Scenario)

## 1. Background
Opening a live synthetic browser profile without locking caused SQLite WAL recovery to alter file SHA-256.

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
Enforcing immutable pre-copy CAS ingestion prevented evidence invalidation cleanly.

## 8. Alternative Explanations
Bit-rot hardware failure ruled out via consistent header byte mutations inside SQLite page 1.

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
- The Sleuth Kit & Autopsy Official Docs — https://www.sleuthkit.org/
- NIST SP 800-86 Guide to Integrating Forensic Techniques into Incident Response — https://csrc.nist.gov/
- Wireshark & Plaso/Timesketch Docs — https://www.wireshark.org/ & https://plaso.readthedocs.io/
