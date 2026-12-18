# Assessment Rubric — LAB-05-04

| Criterion | Weight | Pass Condition |
|---|---|---|
| Scope & Authorization Validation | 20% | Domain TXT token verified before triage |
| Risk Triage Accuracy | 40% | Active credential vs email-only vs decommissioned correctly prioritized |
| *k*-Anonymity & Bystander Redaction | 20% | 5-char prefix match + bystander email scrubbed in output report |
| Automated Verification | 20% | `verify_lab.py` exits `0` |
