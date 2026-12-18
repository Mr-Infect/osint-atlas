# Lesson 10-28: Professional Dark Web Investigation and Reporting

**Lesson ID:** `10-28` | **Estimated Study Duration:** 80 minutes | **Prerequisites:** `10-01` through `10-27` | **Classification:** Certification-Supporting (`GOSI-OBJ-01`, `ICD 203`)

## Learning Objectives
1. Deliver decision-grade Dark Web intelligence products tailored accurately to C-suite executives (`BLUF`, business risk, containment actions) vs. SOC engineers (`defanged IOCs`, `MITRE ATT&CK`, validated `STIX 2.1`).
2. Uphold `ICD 203` analytic standards: explicitly distinguish raw forum/extortion claims from corroborated facts, state intelligence gaps, and document alternative explanations (`ACH`).
3. Execute post-incident archive purge and key/snapshot sanitization cleanly (`SOP-DW-14`, `SOP-DW-15`).

---

## 1. Dual-Audience Intelligence Deliverables
A raw unedited `.onion` forum dump never belongs on a board deck. Effective Module 10 deliverables separate cleanly into:
- **Executive Threat Briefing** (`1 page`): Bottom Line Up Front (`BLUF`), scope impact (`Verified Breach vs Uncorroborated Recycling`), calibrated Admiralty + Confidence rating, immediate containment actions (MFA/session revocation), and explicit uncertainty.
- **Technical Defender Annex**: Defanged IOCs (`[domain-name:value = '...']` inside `STIX 2.1`), `MITRE ATT&CK` technique mappings (`T1486`, `T1539`), YARA/Sigma references, OpenPGP key continuity notes, and full SHA-256 chain-of-custody manifest links!

## 2. Final Pre-Release Peer-Review Gate
- Every claim traces strictly back to a verified `Admiralty`-graded item (`no unattributed rumors presented as fact`).
- No live `.onion` criminal addresses, unredacted real PII, or raw active credentials appear inside any report artifact.
- Retention & purge schedules (`SOP-DW-15`) and temporary `GNUPGHOME` cleanup are verified complete.

## 3. References & Capstone Transition
Complete the **14 Dark Web Laboratories (`LAB-10-01`–`10-14`)**, run scenarios inside [`cyber-range/`](../cyber-range/README.md), and prove end-to-end tradecraft on the flagship capstone [**`CAP-P5-02: Dark Web Intelligence`**](../../16-capstone-investigations/capstone-phase-05-dark-web-intelligence/README.md)!
- [`report-templates/`](../report-templates/dark-web-intelligence-assessment.md) & [`SOP-DW-14`](../methodologies/sop-dw-14-executive-intelligence-reporting.md).
