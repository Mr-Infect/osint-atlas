# Report Template: Threat Actor / Intrusion Set Profile

## Reusable Section Structure
1. **Case Metadata & Scope** (`Case ID`, `TLP Marking`, `Authorization Reference`, `UTC Date`)
2. **BLUF (`Bottom Line Up Front`) & Confidence Statement** (`ICD 203`)
3. **Observed Primary Evidence (`Admiralty Code` + `SHA-256` Manifest Reference)**
4. **Alternative Hypotheses (`ACH`) & Analytical Limitations**
5. **Actionable Defensive Recommendations & Retention Expiry**

---

## Completed Fictional Example (`riverwatch.example`)

- **Classification**: `TLP:AMBER` | **Confidence**: Calibrated (`ICD 203`)
- **Summary**: Profiled synthetic intrusion set `VortexVault-Doc` (`Moderately Linked` via PGP key `9A4E...C110`; TTPs: `T1190`, `T1486`). Rejected nationality guesses based on forum slang.
- **Verification Note**: All domains (`*.example`, `*.test`) and IPs (`198.51.100.0/24`) are harmless educational fixtures.
