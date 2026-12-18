# Case Study 05-02: Organizational Impersonation Assessment

**Case ID:** `CS-05-02` | **Status:** Synthetic Educational Scenario (Zero Real PII) | **Related Modules & Labs:** `05-04`, `05-10`, `LAB-05-03`

---

## 1. Background & Intelligence Requirements
Fictional civic infrastructure vendor `Northwind Civic Systems` received two reports: job applicants receiving fake offer letters referencing `@careers-northwind-civic.example`, and an urgent wire-diversion email referencing an external recruiter profile. Meanwhile, an internal HR scan independently flagged a newly created social profile belonging to an actual new hire (`PROF-B`), nearly causing an accidental internal takedown mistake!

- **PIR-01**: Separate active brand impersonation infrastructure/accounts from legitimate staff and non-deceptive commentary.
- **PIR-02**: Establish verifiable technical evidence suitable for registrar abuse and platform takedown requests.

## 2. Collection Methodology & Evidence
- Inspected synthetic `.eml` authentication metadata (`Authentication-Results`, `Reply-To`, `DMARC`), domain RDAP creation timestamps, bidirectional official website directory links, and historical topic continuity (`LAB-05-03/fixtures/authenticity_case.json`).

## 3. Analysis & Alternative Hypotheses
| Profile | Primary Red Flag Observed | Alternative Hypothesis Considered | Verification Outcome |
|---|---|---|---|
| `PROF-A` | Cloned official bio, claims 2016 tenure on 6-day-old account + `careers-northwind-civic.example` | Newly hired regional recruiter? | **Rejected** — official org directory omits `PROF-A`; linked domain RDAP is 6 days old and requests off-platform payments (**Adversarial Impersonation, High Confidence**). |
| `PROF-B` | Account age is only `9` days | Fresh impersonation lure? | **Confirmed Legitimate** — `northwind-civic.example/team` provides bidirectional verification (`Tier 2`) matching start year `2026`. |
| `PROF-C` | 2018 account age (looks "established"!) | Long-tenured real staff? | **Compromised/Repurposed Impersonation** — abrupt pivot from historical posts + external `@tempmail.example` contact + off-platform wire solicitation. |
| `PROF-D` | Uses company name in handle | Confusing brand fraud? | **Non-Deceptive Parody** — explicitly self-labeled satire, zero phishing links or impersonation fraud indicators. |

## 4. Findings, Confidence & Defensive Recommendations
- **Confirmed Impersonation (`High Confidence`)**: `PROF-A` and `PROF-C` plus lookalike domain `careers-northwind-civic.example`.
- **Actions Recommended**:
  1. Submit preserved evidence hashes (`manifest.json`), RDAP registration logs, and bidirectional non-affiliation statement to platform Trust & Safety for `PROF-A`/`PROF-C` suspension.
  2. File registrar abuse complaint on `careers-northwind-civic.example`.
  3. Enforce `DMARC p=reject` on `northwind-civic.example` and publish an official Careers verification advisory linking only canonical corporate profiles (`PROF-B`).

## 5. Lessons Learned
- Account age cuts both ways: new accounts can be real new hires (`PROF-B`), and 8-year-old accounts can be stolen/repurposed impersonators (`PROF-C`). Always triangulate **bidirectional domain ties**, **claimed-vs-actual timeline fit**, and **behavioral lures**.

**References:**
- `M05-REF-01`: RFC 5322 / Mail Provenance
- `M05-REF-13`: Berkeley Protocol Ch. 6–7
