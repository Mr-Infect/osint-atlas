# Module 05 — Learning Objectives

Upon completing Module 05, the student will be able to:

1. **Decompose Digital Identities**: Distinguish immutable/scoped identifiers from mutable attributes, classify direct versus indirect attribution evidence, and construct selector-driven collection matrices (`05-01`, `05-02`).
2. **Evaluate Handle, Email, and Phone Context**: Explain entropy and collision probabilities for usernames, email local-parts (sub-addressing, RFC 5322 headers vs display names), MX/SPF/DMARC domain context, and E.164 / NANP / Ofcom telephone metadata limitations (`05-03`, `05-04`, `05-05`).
3. **Engineer Explainable Record Linkage**: Normalize records, select blocking keys (`O(n^2)` avoidance), implement Levenshtein, Jaro-Winkler, and token Jaccard metrics, configure weighted scoring, and measure precision, recall, and F1 against ground truth (`05-07`, `05-08`).
4. **Prevent False Attribution**: Identify username squatting, recycled phone numbers, homograph lookalikes, name collisions, and confirmation bias; apply Analysis of Competing Hypotheses (ACH) before linking accounts (`05-06`, `05-09`).
5. **Assess Account Authenticity & Impersonation**: Evaluate temporal anomalies, cross-platform inconsistencies, recycled/purchased account markers, and brand-impersonation patterns (`05-10`, `LAB-05-03`).
6. **Conduct Authorized Breach Exposure Triage**: Explain domain-scoped exposure checks, HIBP *k*-anonymity prefix validation (`SHA-1` 5-hex prefix without sending plaintext), risk prioritization, and credential-rotation remediation without handling raw leaked passwords (`05-11`, `LAB-05-04`).
7. **Apply Privacy-Preserving Controls**: Enforce proportionality, necessity, pseudonymization, data minimization, and retention limits in corporate and defensive identity workflows (`05-12`, `05-13`).
