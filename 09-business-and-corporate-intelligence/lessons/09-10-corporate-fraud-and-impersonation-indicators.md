# Lesson 09-10: Corporate Fraud and Impersonation Indicators

**Lesson ID:** `09-10` | **Estimated Study Duration:** 80 minutes | **Prerequisites:** `08-14`, `09-06` | **GOSI Alignment:** `GOSI-OBJ-06`

## Learning Objectives
1. Detect corporate cloning/impersonation schemes mimicking established legal entities using lookalike domains, copied registry numbers, and spoofed invoice `.eml` files.
2. Separate legitimate rapid growth or virtual-office usage from multi-layer corroborating fraud indicators (`copied website branding`, `unaligned DMARC`, `hijacked dissolved entity`).
3. Report impersonation risk neutrally without crossing into defamation or unauthorized active disruption.

---

## 1. Corporate Cloning & Dissolved-Entity Revival
Fraudsters rarely invent whole operating tracks from scratch; instead they commit **corporate identity hijacking**:
- **Cloned Firm (`Brand Mimicry`)**: Register `harborfreight-logistics-portal.test`, copy the real company's public registration number and executive headshots onto a template website, and issue spoofed procurement invoices (`08-14`).
- **Dormant / Dissolved Takeover**: Re-register a recently struck-off historical company's expired domain (`08-07`), leveraging old archived reputation citations cleanly while having zero link to original founders!

## 2. Verifying Legitimate vs. Impersonated Counterparties
1. **Cross-Verify Website Domain Against Official Registry**: Verify whether `bank/invoice domain` traces back to the registered entity's historical `SEC`/`Companies House` filings or official press releases (`Wayback Machine` pre-drop continuity).
2. **Email Alignment Check**: Confirm vendor onboarding messages carry `DMARC=pass` aligned with the official domain (`osint-eml`).
3. **Document Metadata Check (`07-03`)**: Check whether uploaded company audit PDFs carry freshly synthesized consumer creator tags contradicting claimed years-old issuance.

## 3. References & Next Steps
- UK FCA Warning List & Clone Firm Guidance: [https://www.fca.org.uk/](https://www.fca.org.uk/).
- **Next Lesson:** [09-11: Brand Protection and Digital Exposure](09-11-brand-protection-and-digital-exposure.md)
