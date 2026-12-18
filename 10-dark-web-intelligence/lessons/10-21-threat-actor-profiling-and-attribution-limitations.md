# Lesson 10-21: Threat Actor Profiling and Attribution Limitations

**Lesson ID:** `10-21` | **Estimated Study Duration:** 90 minutes | **Prerequisites:** `01-04`, `08-17`, `10-14` | **Classification:** Advanced CTI Specialization

## Learning Objectives
1. Differentiate accurately among **Threat Actor**, **Intrusion Set**, **Campaign**, **Malware Family**, **Tool**, and **Observable Indicator** (`STIX 2.1` semantics).
2. Refute five pervasive false-attribution shortcuts (`shared tools`, `shared VPS/CDN infrastructure`, `language/keyboard layout`, `activity-hour timezones`, and `copied aliases`).
3. Apply structured **Competing Hypotheses (`ACH`)** and ICD-203 confidence calibration to synthetic actor profiles (`LAB-10-10`).

---

## 1. Taxonomy Discipline (`Intrusion Set != Campaign != Malware`)
- **Campaign**: Bounded temporal wave of intrusions sharing an objective (e.g., *Q4 Municipal Portal Spoof Campaign*).
- **Intrusion Set / Activity Cluster**: Long-lived collection of adversarial TTPs and infrastructure linked logically over time (`APT-Doc-Alpha` / `UNC-...`) *even before* human real-world identification is known.
- **Threat Actor**: Distinct verified human individual or state/organized collective behind one or more intrusion sets.

## 2. Five Classic Attribution Fallacies
1. **Shared Tools**: Renting an identical commercial loader or open-source scanner proves shared tool selection, zero shared operator control (`10-20`).
2. **Shared Cloud/CDN IPs**: Two campaigns hitting `203.0.113.50` reflect shared VPS hosting or CDN edges (`08-17`).
3. **Human Language Strings**: Commenting in Russian, Mandarin, Spanish, or English—or adding intentional decoy strings (*False Flag*!)—cannot confirm nationality safely.
4. **Operating Hours / UTC Activity Peaks**: Shift teams working overnight or running scheduled automated bots mimic foreign timezones cleanly (`06-06`).
5. **Reused Handle Strings**: Threat actors sell handles, suffer impersonation, and mimic famous aliases (`10-14`).

## 3. References & Next Steps
- [`SOP-DW-09: Threat Actor Profile Construction`](../methodologies/sop-dw-09-threat-actor-profile-construction.md) & ODNI ICD 203 (`SOURCES.md`).
- **Next Lesson:** [10-22: Threat Intelligence Indicators and MITRE ATT&CK](10-22-threat-intelligence-indicators-and-mitre-attack.md)
