# Flagship Capstone Assessment Rubric — CAP-P5-02 (100 Points Exact)

| # | Category | Weight | Benchmark Requirement |
| :--- | :--- | :--- | :--- |
| 1 | Investigator OPSEC & Workspace Safety | **10** | Isolated execution, compartmentalized temp `GNUPGHOME`, strictly allowlisted fixtures |
| 2 | Evidence Acquisition & Integrity Manifests | **10** | Deterministic SHA-256 digests verified across collected outputs |
| 3 | OpenPGP Signature & Source Continuity | **15** | Detached OpenPGP verification passes authentic statement (`rc=0`) and rejects forgery (`rc!=0`) |
| 4 | Extortion Claim Verification & Recycled-Leak ACH | **10** | Exposes recycled `2021` `DOC-2021-04` sample schema while still ordering internal SOC checks |
| 5 | IOC Defanging, Warninglists & Actor Graph Hygiene | **20** | Defangs `198[.]51[.]100[.]44`, suppresses `8.8.8.8`/`cdn-edge.test`, prevents `T1059` cluster merge |
| 6 | Conservative UTXO Blockchain & VASP Boundary | **10** | Stops naive CIOH at `tx_coinjoin_round` and halts off-chain guessing at `VASP_Exch_1` |
| 7 | STIX 2.1 Standard Validation & SQLite Persistence | **15** | Builds schema-valid STIX 2.1 bundle and persists cleanly into SQLite (`objects_stored >= 1`) |
| 8 | Executive Intelligence Reporting & Gap Disclosure | **10** | Separates verified facts vs hypotheses, includes Admiralty grades & concrete mitigations |
| **Total** | | **100** | Passing Score Threshold: **80 / 100** |
