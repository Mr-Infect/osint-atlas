# Lesson 05-13: Privacy-Preserving Investigation Workflows

**Lesson ID:** `05-13` | **Estimated Duration:** 70 minutes | **Prerequisites:** `05-01`–`05-12`, Module 02 (`02-11`, `02-12`)

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Enforce **necessity, proportionality, and data minimization** across collection, storage, analysis, and reporting.
2. Separate **investigative workspaces** (`raw vaulted evidence` vs. `pseudonymized analytical views` vs. `redacted stakeholder deliverables`).
3. Apply regex/selector masking and local hashing workflows before sharing evidence across teams or generating AI summaries.
4. Establish defensible **retention, access-control, and secure deletion policies** at case closure.

---

## 1. Publicly Accessible Does Not Mean Unregulated or Risk-Free
Publicly indexed profiles, breach notifications, and registry records frequently contain third-party personal data belonging to innocent bystanders: coworkers CC'd on emails, family surnames listed in unrelated public registries, or private citizens caught in handle collisions. Under modern privacy frameworks (such as GDPR Principles of **Data Minimization** and **Purpose Limitation**) and professional ethics (`ETHICS.md`), an investigator must minimize collateral exposure at every step.

---

## 2. Three-Tier Privacy-Preserving Data Architecture

```
  [Zone A: Encrypted Raw Evidence Vault] (Strict need-to-know, SHA-256 manifest, GPG/LUKS)
                     |
           (Extract PIR-Required Fields + Redact Bystanders)
                     v
  [Zone B: Pseudonymized Analysis Table] (Tokenized IDs ID-001, hashed cross-keys locally)
                     |
           (Aggregate Findings + Targeted Redaction for Reporting)
                     v
  [Zone C: Stakeholder Intelligence Report] (Zero bystander PII, zero raw passwords, calibrated confidence)
```

### Practical Rules Inside Each Zone
1. **Collection Minimization**: Do not archive an entire 50-page forum thread or scrape 10,000 unrelated employee profiles when the PIR only authorizes verifying two vendor signatories.
2. **Bystander Redaction**: Before exporting CSV/JSON artifacts for reporting, mask non-target third-party emails (`[REDACTED-EMAIL]`), synthetic phones, or unrelated staff records.
3. **Never Transmit Collected Evidence to External Public AI APIs (`AGENTS.md` Rule)**: Feeding sensitive case notes or unredacted personal records into third-party hosted LLMs leaks client and subject data; use redacted local files or air-gapped local CPU tools (`Module 14`).
4. **Retention & Cleanup Discipline**: Every investigation carries a scheduled retention review date—verify deliverables, scrub temporary `lab-work/` or unencrypted scratch CSVs cleanly after final archive sealing.

```bash
# Command Type: Local processing (deterministic bystander email scrubbing in Python)
.venv/bin/python -c '
import re
sample = "Vendor check passed for primary org contact; bystander personal@example.org removed."
redacted, count = re.subn(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", "[REDACTED-EMAIL]", sample)
print("Redacted:", redacted)
print("Count   :", count)
'
```

- **What it does**: Runs a deterministic local regex redaction pass to scrub bystander email selectors before generating stakeholder summaries.
- **Expected output**: Masked text (`[REDACTED-EMAIL]`) plus replacement count for audit logging.

---

## 3. End-of-Module Case Hygiene Checklist
Before marking any Module 05 investigation complete:
- [ ] Written authorization & PIR scope archived.
- [ ] Synthetic/real boundary upheld (no stalking/doxxing, no credential stuffing, no raw leaked secret dumps).
- [ ] Raw artifacts hashed (`osint-manifest`) in encrypted/restricted storage.
- [ ] Excluded collisions documented separately so innocent subjects are explicitly cleared.
- [ ] Report contains only PIR-necessary selectors, bystander redactions applied, and explicit confidence + gaps.

---

## 4. Knowledge Check
1. **What is the purpose of separating Zone A (Raw Vault) from Zone B (Pseudonymized Analysis) and Zone C (Stakeholder Report)?**
   - *Answer*: Raw chain-of-custody proof stays intact in restricted Zone A while day-to-day analysis and final reports minimize bystander PII exposure and prevent sensitive data leakage.
2. **Why is sending collected identity artifacts to an external commercial LLM API unsafe during an active investigation?**
   - *Answer*: External APIs may log prompts/outputs outside the investigation trust boundary, violating confidentiality, data-protection duties, and operational security.

---

## 5. Key Takeaways & References
- Collect only what the PIR requires; redact bystander PII systematically before sharing.
- Pair strong evidence integrity (`Zone A` hashes) with strict disclosure minimization (`Zone C`).
- Proceed directly to Module 05 Tool Guides, Synthetic Identity Generator (`osint-id-gen`), Entity Resolver (`osint-resolve`), and Laboratories `LAB-05-01`..`05-04`.

**References:**
- `M05-REF-13`: Berkeley Protocol Ch. 3 & Ch. 4 (Ethical Standards, Privacy, Security)

**Next Recommended Step:** [Module 05 Tool Guides](../tools/rapidfuzz.md) and [LAB-05-01](../labs/lab-05-01-identity-collision-investigation/README.md)
