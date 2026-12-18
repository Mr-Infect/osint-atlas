# Lesson 09-08: Sanctions and Regulatory Risk Intelligence

**Lesson ID:** `09-08` | **Estimated Study Duration:** 85 minutes | **Prerequisites:** `09-04`, `09-07` | **GOSI Alignment:** `GOSI-OBJ-06`

## Learning Objectives
1. Navigate official public sanctions portals (`OFAC SDN/Consolidated`, `UN SC Consolidated List`, `EU Sanctions`, `World Bank Debarred Firms`).
2. Adjudicate screening string matches rigorously using multi-attribute corroboration (`Jurisdiction`, `Reg#`, `LEI`, `Incorporation Date`, `DOB`) to defeat false-positive name collisions.
3. Apply beneficial ownership aggregation rules (`OFAC 50% Rule`) safely during indirect ownership triage.

---

## 1. Official Sanctions & Regulatory Portals (`Verified 2026-12-17`)
- **U.S. Treasury OFAC (`sanctionslist.ofac.treas.gov`)**: Specially Designated Nationals (`SDN`) and non-SDN consolidated lists published cleanly in free XML/CSV/JSON.
- **UN Security Council & European Union Consolidated Lists**: Multi-jurisdictional asset-freeze and travel-ban registries.
- **World Bank Debarred Firms (`worldbank.org`)**: Cross-debarment among multilateral development banks (`ADB`, `EBRD`, `IDB`, `AfDB`) exposing fraud/collusion in public projects.
- **Regulatory Enforcement Actions**: National financial conduct authorities (`SEC Enforcement`, `FCA`, `FINRA`) disclosing historical civil penalties cleanly.

## 2. False-Positive Adjudication Protocol
Common corporate roots (`"Global Trading"`, `"Apex Logistics"`, `"Meridian Maritime"`) produce **dozens of false-positive watchlist hits**! An analyst MUST compare at least **two independent immutable discriminators** before escalating:

| Attribute | Target Entity | Candidate SDN Entry | Adjudication Decision |
|---|---|---|---|
| **Name** | `Meridian Freight Solutions Ltd.` | `Meridian Freight LLC` | String similarity `0.86` (fuzzy candidate only) |
| **Jurisdiction & Reg#** | `United Kingdom (UK #10948211)` | `Country X (#REG-8841)` | **Incompatible (`False Positive`)** |
| **Directors / UBO** | Listed UK citizens since 2012 | Distinct individuals born 1968 | **Clear Exclusion** |

## 3. Practical Verification & Safe Restraint
Never publish unverified screening alerts accusing an uncorroborated namesake company of sanctions evasion; document exact match score vs mismatching discriminators (`osint-corp-dd`) cleanly for compliance counsel review.

## 4. References & Next Steps
- U.S. Treasury OFAC FAQs on 50% Ownership Rule & Consolidated Lists: [https://ofac.treasury.gov/](https://ofac.treasury.gov/).
- **Next Lesson:** [09-09: Public Procurement and Contract Intelligence](09-09-public-procurement-and-contract-intelligence.md)
