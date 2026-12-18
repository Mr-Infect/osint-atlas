# Case Study CS-10-08: False Attribution Caused by Shared Indicators

**Case ID:** `CS-10-08` | **Status:** Fictional CTI Scenario | **Related Lessons:** `08-17`, `10-21`, `10-23`

## 1. Scenario & Intelligence Requirements
An internal threat report linked two fictional groups—**Group Cobalt (`finance sector phishing`)** and **Group Amber (`commodity infostealer distribution`)**—solely because automated scripts found both groups touching `198.51.100.200`, `cdn-edge.test`, and MITRE technique `T1059.001` (`PowerShell`).

## 2. Diagnostic Audit (`osint-dw-actors` + `MISP Warninglist` Check)
1. **Shared Indicator Check (`08-17`)**: `198.51.100.200` resolved in `MISP Warninglists` concepts to a multi-tenant public CDN edge / commercial VPS reverse proxy shared by hundreds of unrelated sites over a 14-month period (`no temporal exclusivity`).
2. **ATT&CK Base-Rate Check (`10-22`)**: `T1059.001` (`PowerShell`) and `T1566` (`Phishing`) occur across >60% of tracked enterprise intrusion sets worldwide—zero discriminating power (`non-diagnostic` under ACH!).
3. **Contradictory Evidence**: Victimology, custom loader hashes, and OpenPGP/STIX confidence markers share zero overlap.

## 3. Findings & Lessons Learned
- **Conclusion (`High Confidence False Cluster Rejection`)**: Separate Group Cobalt and Group Amber immediately in OpenCTI/MISP, removing `198.51.100.200` from auto-blocking and retraining ingestion pipelines (`osint-dw-stix`) to suppress base-rate `ATT&CK` and shared CDN nodes as attribution proof (`10-21`).
