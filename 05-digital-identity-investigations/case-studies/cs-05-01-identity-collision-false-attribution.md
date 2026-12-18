# Case Study 05-01: False Attribution Caused by Identity Collision

**Case ID:** `CS-05-01` | **Status:** Synthetic Educational Scenario (Zero Real PII) | **Related Modules & Labs:** `05-03`, `05-09`, `LAB-05-01`

---

## 1. Background & Intelligence Requirements
During a simulated corporate conflict-of-interest review for `Northwind Civic Systems` (`northwind-civic.example`), an external automated monitoring vendor flagged `"Morgan Ellis"` for undisclosed advocacy conflicts based on an account named `m_ellis_sec` posting policy commentary on an archival community forum (`bristol-radio.example` cluster).

- **PIR-01**: Determine whether the external `m_ellis_sec` forum operator and Northwind's senior auditor `morgan.ellis@northwind-civic.example` are the same individual with High Confidence.

## 2. Investigation Scope & Data Sources
- **Authorized Scope**: Internal onboarding verification records (synthetic `P-01`), public code forge (`P-02`), archived forum export (`P-03`), and conference index (`P-04`).
- **Methods Used (`Local processing`)**: Selector canonicalization, chronological alignment, string similarity + conflict-penalty scoring (`osint-resolve`), and Analysis of Competing Hypotheses (ACH).

## 3. Evidence Summary
| Record ID | Observed Handle | Email Domain | City / Birth Year | Account Age |
|---|---|---|---|---|
| `P-01` (Official Staff) | `m.ellis_sec` | `northwind-civic.example` | Seattle / `1989` | `2020-05` |
| `P-02` (Code Forge) | `m_ellis_sec` | `northwind-civic.example` (`+audit`) | Seattle / `1989` | `2020-06` |
| `P-03` (Community Forum) | `m_ellis_sec` | `bristol-radio.example` | Bristol / `1974` | `2017-02` |

## 4. Technical Analysis & Competing Hypotheses
The external automated screener committed three compounding errors:
1. **Low-Entropy Anchor Overweighting**: Treating `full_name == "Morgan Ellis"` + canonical handle stem `mellissec` as proof without blocking on verified organization domain or email continuity.
2. **Neglecting Sub-addressing & Delimiters**: Missing the clean link between `P-01` and `P-02` (`+audit`), which shared identical `1989` birth cohort and bidirectional repo cross-links back to `northwind-civic.example`.
3. **Zero Conflict Penalty**: Ignoring that `P-03` predates `P-01` in a distinct country (`Bristol`) with a 15-year age divergence (`1974` vs `1989`) and an unrelated radio-club domain.

## 5. Findings, Confidence & Limitations
- **Finding 1 (`High Confidence`)**: `P-01` and `P-02` represent the same synthetic employee (`Morgan Ellis`, Seattle).
- **Finding 2 (`High Confidence`)**: `P-03` is an **innocent identity collision** operated by a separate individual in Bristol; conflict-of-interest escalation must be **rejected** and logged in the investigation's negative-attribution table.
- **Limitation**: In real scenarios lacking public birth-year disclosures, analysts rely instead on historical timeline consistency, timezone posting baselines (`06-06`), and independent institutional links.

## 6. Lessons Learned
1. Automated username checkers (`Sherlock`) only report *string availability*, never *common operator ownership*.
2. Record-linkage models in due diligence **must apply explicit negative conflict penalties** for incompatible org domains and chronological contradictions (`05-07`, `05-12`).

**References:**
- `M05-REF-12`: Fellegi & Sunter (1969) Conflict Scoring
- `M05-REF-13`: Berkeley Protocol Ch. 6 (Verification)
