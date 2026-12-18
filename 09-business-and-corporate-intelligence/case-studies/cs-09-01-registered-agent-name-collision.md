# Case Study CS-09-01: Shared Registered-Agent and Name Collision Analysis

**Case ID:** `CS-09-01` | **Status:** Fictional Educational Scenario | **Related Lessons:** `09-01`, `09-02`, `09-06`, `09-08`

## 1. Background & Requirements
During vendor onboarding, a screening check matched applicant **Meridian Freight Solutions Ltd. (`UK #10948211`)** against two risks: (a) a dissolved Canadian company sharing its registered-agent street suite (`100 Corporate Way Suite 400`), and (b) a synthetic sanctioned firm named **`Meridian Freight LLC`** (`zz_test #SIM-99881`).

## 2. Analysis (`osint-corp-norm` + `osint-corp-dd`)
1. `osint-corp-norm` identified `3` entities sharing `100 Corporate Way Suite 400, London` (`shared_registered_agent_hubs`) plus a US Delaware namesake (`us_de:8891204`), while confirming valid ISO 17442 LEI `5493001KJTIIGC8Y1R12` (`mod 97 == 1`) on `gb:10948211`.
2. `adjudicate_sanctions_hits` evaluated `Meridian Freight Solutions Ltd.` (`gb:10948211`) against `Meridian Freight LLC` (`zz_test:SIM-99881`): incompatible jurisdiction and registration ID cleanly cleared it as `CLEARED_NAME_COLLISION`.

## 3. Findings & Lessons Learned
- **Conclusion (`High Confidence`)**: Reject naive sanctions guilt or conglomerate linkage founded solely on shared registered agents or fuzzy corporate names. Always require secondary registry, LEI, or UBO corroboration (`09-08`).
