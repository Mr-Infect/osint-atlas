# Lesson 09-12: Professional Corporate Due Diligence

**Lesson ID:** `09-12` | **Estimated Study Duration:** 80 minutes | **Prerequisites:** `09-01` through `09-11` | **GOSI Alignment:** `GOSI-OBJ-01`, `GOSI-OBJ-06`

## Learning Objectives
1. Synthesize registry records, UBO equity chains, 3-year financial trends, sanctions screening adjudications, procurement history, and digital domain posture into an executable corporate due diligence report.
2. Score findings using `osint-corp-dd` while strictly separating **Verified Public Records**, **Elevated Risk Indicators**, and **Jurisdictional Visibility Gaps**.
3. Apply peer review and ACH counterfactual testing to prevent one misleading flag from condemning legitimate counterparties.

---

## 1. End-to-End Corporate Due Diligence Workflow

![Corporate Due Diligence Workflow](../assets/corporate-due-diligence-workflow.svg)

Every decision-grade Corporate Due Diligence deliverable answers five structured tests:
1. **Identity & Good Standing**: Confirmed registration number, status (`Active`), jurisdiction, and validated ISO 17442 `LEI` if present.
2. **Ownership & Governance**: Direct/indirect `UBO` tree (`>= 25%`), officer continuity, and non-equity control notes.
3. **Financial & Operational Substance**: Multi-year liquidity/leverage (`Current`, `Debt/Equity`, `OCF`), auditor caveats, procurement delivery track.
4. **Sanctions & Reputational Adjudication**: Multi-discriminator clearance of watchlist false-positive string collisions.
5. **Digital Footprint Hygiene**: Official corporate domain portfolio (`DMARC`, TLS/CAA) vs impersonation exposure.

## 2. Executing Automated Triage (`Local processing`)

```bash
# Local processing: generate a unified due diligence scorecard from synthetic module datasets
.venv/bin/osint-corp-dd \
  --entities 09-business-and-corporate-intelligence/datasets/synthetic_corporates.json \
  --ownership 09-business-and-corporate-intelligence/datasets/synthetic_ownership.json \
  --financials 09-business-and-corporate-intelligence/datasets/synthetic_financials.json \
  --sanctions 09-business-and-corporate-intelligence/datasets/synthetic_sanctions.json
```

## 3. References & Transition
- FATF Guidance on Transparency and Beneficial Ownership & `CURRICULUM_MAP.md`.
- Next: Apply Module 09 workflows across the **11 Tool Guides**, **5 Labs (`LAB-09-01`–`09-05`)**, and **40 Assessment Questions**!
