# Case Study CS-10-05: Conflicting Data Exposure Claim Verification

**Case ID:** `CS-10-05` | **Status:** Fictional Educational Scenario | **Related Lessons:** `10-11`, `10-15`, `10-19`

## 1. Background & Intelligence Requirements
Municipal health portal **`med-portal.example`** received an extortion notice citing a synthetic dark web forum post (`"FRESH Nov 2026 Med-Portal DB — 85,000 Patient Logins"`).
- **PIR**: Determine whether the claim represents a genuine November 2026 compromise requiring emergency patient breach notification or recycled historical data.

## 2. Evidence & Verification (`Local processing`)
1. **No Stolen Dump Acquisition**: Per `ETHICS.md` & `SOP-DW-08`, analysts never downloaded raw victim credentials; they analyzed redacted schema metadata snippets + internal IAM telemetry cleanly.
2. **Contradictory Clues**:
   - Post text showcased deprecated table column `legacy_fax_pager` decommissioned cleanly across `med-portal.example` databases back in **March 2021** (`internal schema changelog verified`).
   - Posting account (`BrokerZero_99`) was created 3 days prior with 4 suspicious instant 5-star vouches (`10-14` sockpuppet alert).
   - Sample email hashes referenced `@old-contractor-2020.test` partner addresses already rotated in 2021!

## 3. Findings, Confidence & Recommendations
- **Finding (`High Confidence`)**: Claimed 2026 breach is **recycled/fabricated data** derived from a closed 2020 third-party marketing partner incident rather than a live `med-portal.example` core intrusion (`CISA/IR` alert downgraded cleanly from Critical Crisis to Monitoring).
- **Defensive Actions**: Verify legacy contractor accounts remain disabled cleanly, enforce MFA/token rotation hygiene, and document ACH rejection of live breach for executive leadership.
