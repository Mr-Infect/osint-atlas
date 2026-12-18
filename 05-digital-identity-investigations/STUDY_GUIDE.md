# Module 05 — Study Guide

## Recommended Study Sequence

| Week / Block | Content | Hands-On Output |
|---|---|---|
| Block 1 (Theory & Selectors) | `05-01` through `05-06`, `SOURCES.md`, `identity-resolution-cheatsheet.md` | Selector matrix + manual cross-verification checklist |
| Block 2 (Record Linkage Engineering) | `05-07`, `05-08`, `rapidfuzz.md`, `sqlite-record-linkage.md`, `networkx.md`, `LAB-05-02` | Working deterministic/probabilistic resolver evaluated on precision/recall/F1 |
| Block 3 (Attribution, Collisions & Fraud) | `05-09`, `05-10`, `maltego-ce.md`, `spiderfoot.md`, `sherlock.md`, `LAB-05-01`, `LAB-05-03`, `cs-05-01`, `cs-05-02` | Disambiguation memos separating false-lead collisions from genuine org impersonation |
| Block 4 (Authorized Exposure & Ethics) | `05-11`, `05-12`, `05-13`, `have-i-been-pwned.md`, `phonenumbers.md`, `LAB-05-04`, 50-question assessment | Scoped exposure risk report with >= 85% score on unseen M05 bank |

## Critical Analytical Mindset Rules
- **Similarity != Identity**: An identical username (`alex_mercer_07`) across two independent services is *hypothesis-generating*, never proof of common control.
- **Measure Your Error Modes**: Always evaluate automated linkage scripts with a confusion matrix before trusting match counts on unseen data.
- **Protect Non-Target Privacy**: Mask/redact unrelated third-party PII in evidence bundles and store only fields strictly required by the PIR.
