# Lesson 10-12: Intelligence Requirements and Collection Planning

**Lesson ID:** `10-12` | **Estimated Study Duration:** 80 minutes | **Prerequisites:** `01-02`, `10-04`, `10-11` | **Classification:** Certification-Supporting (`GOSI-OBJ-01`)

## Learning Objectives
1. Design an end-to-end 18-step bounded Dark Web collection workflow driven by explicit **Priority Intelligence Requirements (`PIRs`)**.
2. Enforce **explicit Source Allowlists** and data-minimization bounds instead of indiscriminate crawling.
3. Execute **Mandatory Stop Conditions** and legal/policy escalation when unexpected sensitive or unlawful data surfaces.

---

## 1. The 18-Step Professional Dark Web Collection Pipeline
Rather than "browsing randomly," intelligence operations execute disciplined repeatable steps (`SOP-DW-03`, `SOP-DW-05`):
1. **Define PIRs & Scope**: Specify exact protected asset keywords, domains, ASNs, and legal boundaries.
2. **Written Authorization**: Confirm written program authorization covering retention, handling, and escalation contacts.
3. **Allowlist Authorized Sources**: Select pre-approved public advisories, trusted CTI feeds, and authorized simulation mirrors—*never* open unvetted criminal dumps (`ETHICS.md`).
4. **Threat Model & Hardening (`10-04`)**: Prepare disposable snapshot + `Safest` browser/offline collector (`SOP-DW-02`).
5. **Preserve Evidence (`10-15`)**: Record UTC timestamp, source URL/feed ID, raw byte preservation, SHA-256 hash, and provenance manifest (`osint-manifest`).
6. **Extract, Deduplicate & Correlate**: Normalize timestamps (`ISO 8601 UTC`), map indicators (`osint-dw-ioc`), evaluate alternative explanations (`ACH`), calibrate confidence, report cleanly, and enforce scheduled deletion/retention (`SOP-DW-15`).

## 2. Mandatory Stop Conditions & Sensitive Data Escalation (`SOP-DW-15`)
Immediately **HALT** collection if an investigation unexpectedly encounters:
- Live unredacted sensitive personal health, financial, or real leaked credential dumps (`never download or redistribute`).
- Indicators of ongoing active intrusion requiring immediate internal IR containment rather than slow OSINT cataloging.
- Any unlawful material (`CSAM` or clear imminent physical harm) requiring immediate legal/security officer notification per jurisdictional law.

## 3. References & Next Steps
- [`SOP-DW-03`](../methodologies/sop-dw-03-source-selection-and-collection-planning.md) & [`SOP-DW-15`](../methodologies/sop-dw-15-sensitive-material-handling-and-escalation.md).
- **Next Lesson:** [10-13: Dark Web Search and Source Discovery Methodology](10-13-dark-web-search-and-source-discovery-methodology.md)
