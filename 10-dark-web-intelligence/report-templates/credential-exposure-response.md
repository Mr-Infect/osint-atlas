# Report Template: Credential Exposure Response Assessment

## Reusable Section Structure
1. **Case Metadata & Scope** (`Case ID`, `TLP Marking`, `Authorization Reference`, `UTC Date`)
2. **BLUF (`Bottom Line Up Front`) & Confidence Statement** (`ICD 203`)
3. **Observed Primary Evidence (`Admiralty Code` + `SHA-256` Manifest Reference)**
4. **Alternative Hypotheses (`ACH`) & Analytical Limitations**
5. **Actionable Defensive Recommendations & Retention Expiry**

---

## Completed Fictional Example (`riverwatch.example`)

- **Classification**: `TLP:AMBER` | **Confidence**: Calibrated (`ICD 203`)
- **Summary**: Evaluated synthetic 1,200-row contractor domain alert without storing plaintext passwords; rotated 14 legacy vendor service accounts cleanly (`Zero unauthorized logins observed`).
- **Verification Note**: All domains (`*.example`, `*.test`) and IPs (`198.51.100.0/24`) are harmless educational fixtures.
