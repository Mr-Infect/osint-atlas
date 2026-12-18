# Case Study 03-02: False Conclusions Caused by Circular Reporting (Reconstructed Educational Scenario)

- **Case Study ID**: `cs-03-02`
- **Classification**: Reconstructed educational scenario (`harbor-gazette.example`, `northstar-group.example`)
- **Primary Concept**: Why counting five search hits without tracing `origin_id` causes false corroboration.

## 1. Background & Investigation Requirements
During an open-source supply-chain check, five search results appeared claiming **Northstar Group (`northstar-group.example`)** closed its Port Facility B in November 2026.

## 2. Evidence & Analysis (`osint-cite`)
Tracing each article back to its primary attribution (`LAB-03-06` corpus):
1. `CIT-1` (`harbor-gazette.example`): Anonymous reader tip without supporting municipal record (`F4`, `origin_id: OR-TIP-01`).
2. `CIT-2`, `CIT-3`, `CIT-4` (three regional trade aggregators): All three articles quoted `harbor-gazette.example` verbatim (`D4`, `origin_id: OR-TIP-01`).
3. `CIT-5` (`port-authority.gov.example` official RSS bulletin): Public berth schedule and customs manifest dated `2026-12-01` showing Facility B actively unloading shipments (`A1`, `origin_id: OR-PORT-AUTH`).

## 3. Alternative Explanations, Findings & Confidence
- **Initial Error**: Treating `CIT-1..CIT-4` as four independent news confirmations overrode `CIT-5`.
- **Corrected Finding**: `CIT-1..CIT-4` collapse to **1 unverified origin** (`OR-TIP-01`, circular reporting cluster), directly refuted by authoritative primary port authority operations (`A1`).
- **Confidence**: Moderate-to-High that Facility B remained operational; gap: check whether Facility B reduced weekend shifts (partial closure nuance).

## 4. Lessons Learned & References
1. **Discovery ≠ Validation**: Always map `origin_id` chains (`osint-cite`) and search for official primary registries before counting search hits.
2. **References**: ICD 203 (<https://www.dni.gov/files/documents/ICD/ICD_203_Analytic_Standards.pdf>, accessed 2026-12-16); US DoD JP 2-0 (<https://irp.fas.org/doddir/dod/jp2_0.pdf>, accessed 2026-12-16).
