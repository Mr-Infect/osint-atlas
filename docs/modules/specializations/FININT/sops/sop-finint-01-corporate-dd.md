# SOP: Corporate Due Diligence

## 1. Purpose
Standardize repeatable, evidence-grounded execution within the OSINT-ATLAS environment.

## 2. Scope
Applies exclusively to authorized `FININT` investigations and offline laboratory datasets.

## 3. Authorization Requirements
Written investigative authorization and explicit target/domain allowlist before collection.

## 4. Roles and Responsibilities
Collection Analyst captures primary hashes; Lead Analyst validates provenance; Engineering Reviewer verifies tooling.

## 5. Prerequisites
Active case record inside `IntelligenceDatabase` + `.venv` environment.

## 6. Required Tools
See [TOOL_SELECTION_MATRIX.md](../TOOL_SELECTION_MATRIX.md) & Workbench `/api/specializations`.

## 7. Inputs
Signed PIRs, scope boundaries, and raw synthetic or public evidence artifacts.

## 8. Step-by-Step Procedure
1. Capture statutory registration + LEI.
2. Build entity hierarchy in `corp_ownership_graph`.
3. Verify filing freshness and currency.

## 9. Decision Points
Escalate whenever evidence conflicts across sources or touches out-of-scope entities.

## 10. Validation Checks
Verify SHA-256 digests (`osint-hash`), UTC timestamps (`osint-time`), and `[EV-*]` citations (`audit_generated_claims`).

## 11. Escalation Conditions
Immediate halt upon unexpected personal PII, illicit material, or authentication barriers.

## 12. Expected Outputs
Hash-verified evidence record, normalized tables, and peer-reviewed brief.

## 13. Reporting Requirements
Separate Observed Facts from Analytical Judgments and assign explicit Admiralty + confidence levels.

## 14. Limitations
Synthetic and retrospective public data cannot replace live operational telemetry or legal forensics warrants.

## 15. References
- SEC EDGAR Public API Docs — https://www.sec.gov/edgar/searchedgar/accessing-edgar-data
- UK Companies House API & GLEIF LEI — https://www.gleif.org/
- OFAC & UN Security Council Public Sanctions Lists — https://ofac.treasury.gov/
