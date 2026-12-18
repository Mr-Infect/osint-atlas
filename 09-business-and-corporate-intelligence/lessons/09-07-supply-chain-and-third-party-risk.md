# Lesson 09-07: Supply-Chain and Third-Party Risk

**Lesson ID:** `09-07` | **Estimated Study Duration:** 80 minutes | **Prerequisites:** `09-05`, `09-06` | **GOSI Alignment:** `GOSI-OBJ-06`

## Learning Objectives
1. Map Tier-1 direct vendors alongside hidden Tier-2/Tier-3 upstream sub-suppliers and SaaS infrastructure dependencies.
2. Identify single-source concentration bottlenecks, financial distress warnings, and opaque shell intermediaries in vendor onboarding.
3. Combine open shipping/import manifests, DNS `CNAME`/`MX` dependencies, and corporate filings into balanced Third-Party Risk Management (`TPRM`) reports.

---

## 1. Beyond Tier-1: Supply-Chain Dependency Blind Spots
Organizations routinely audit their direct **Tier-1 contractor** (`Horizon Systems Test LLC`), yet suffer operational shutdowns when *every* bidding contractor depends invisibly on the exact same **Tier-2 sub-component factory** or single cloud region (`Supply-Chain Concentration Risk`).

![Supply Chain Tier Risk](../assets/supply-chain-and-third-party-risk.svg)

## 2. Reproducible Supply-Chain OSINT Signals
- **Corporate & Geographic Continuity**: Does the vendor claiming `"30 years domestic manufacturing"` turn out to be a 4-month-old single-person shell company with zero warehouse lease?
- **Financial Cushion (`09-05`)**: `Current Ratio < 1.0` combined with surging short-term debt raises sudden supplier insolvency or non-delivery likelihood mid-project.
- **Technical Dependency Audit (`08-12`, `08-16`)**: Passive DNS `CNAME`, `SPF`, and `CT logs` confirm whether an organization claiming an air-gapped sovereign SaaS portal secretly proxies traffic through shared third-party SaaS infrastructure.

## 3. Common Mistakes & Limitations
Small legitimate family businesses or specialized consultancies often maintain modest public assets or zero public trade-bill feeds; treat missing public shipment data as a gap requiring direct vendor questionnaire clarification rather than disqualification.

## 4. References & Next Steps
- NIST `SP 800-161` Supply Chain Risk Management Concepts: [https://csrc.nist.gov/pubs/sp/800/161/r1/final](https://csrc.nist.gov/pubs/sp/800/161/r1/final).
- **Next Lesson:** [09-08: Sanctions and Regulatory Risk Intelligence](09-08-sanctions-and-regulatory-risk-intelligence.md)
