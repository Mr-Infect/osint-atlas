# Lesson 02-12: Research Account and Data Management

- **Lesson ID**: `02-12`
- **Estimated Study Duration**: 90 minutes
- **Prerequisites**: [`02-11`](02-11-encryption-and-secure-evidence-storage.md)

## 1. Why Account & Data Hygiene Determines Investigation Credibility

Many social and web platforms restrict unauthenticated viewing, tempting analysts to log in with personal accounts or poorly planned throwaway ("research" / sock-puppet) accounts. Both mistakes create severe risks: personal accounts immediately expose your real identity and employer to platform graphs and target notifications, while poorly isolated research accounts violate platform Terms of Service, burn investigative continuity when suspended, or cross-link unrelated cases.

## 2. Core Principles of Research Account Ethics & Compartmentalization

1. **Minimize Login Requirement First**: Ask *"Can I answer this PIR using public unauthenticated feeds, official registries, RSS, or archives without logging in at all?"* Passive non-authenticated collection avoids platform interaction risk entirely.
2. **Never Impersonate Real People or Protected Entities**: Creating fake personas using real people's photographs, real organization titles, or misleading credentials is unethical and often illegal. Use clearly non-deceptive research identities where authorized by organizational policy, and respect platform Terms of Service.
3. **Strict Compartment Boundaries**:
   - **Never** reuse personal phone numbers, personal recovery emails, personal credit cards, or personal devices for research accounts.
   - **Never** mix two unrelated client investigations inside the same account or browser profile.
   - Store all account metadata (creation UTC date, compartment name, authorized purpose, proxy/VM profile used) inside an encrypted **KeePassXC** database.

## 3. Data Retention, Minimization & Archival (**ArchiveBox** / **Obsidian**)

```mermaid
flowchart LR
    C["Authorized Collection"] --> MIN["Data Minimization Filter (Keep only PIR-relevant facts)"]
    MIN --> ARC["Local Preservation (ArchiveBox WARC/HTML + SHA-256 Manifest)"]
    MIN --> OBS["Local Markdown Vault (Obsidian / Git, Cloud Sync OFF)"]
    ARC --> RET["Retention Review & Redaction (Expire / Purge after Case Closure)"]
```
*Caption: Lifecycle of Collected Research Data from Minimization to Retention Purge (original diagram).*

- **ArchiveBox**: Self-hosted open-source archiver (<https://github.com/ArchiveBox/ArchiveBox>) saving HTML, PDF, screenshots, and standard **WARC** snapshots locally—eliminating dependence on external commercial cloud capture services for sensitive cases.
- **Obsidian (Local Vault Mode)**: Keeps case notes strictly in local Markdown folders without enabling cloud sync plugins containing third-party trackers.
- **Retention Discipline**: Every case folder must define a retention date (`90 days`, `1 year`, etc.). Keeping stale personal data from completed projects violates privacy principles (GDPR-aligned minimization) and increases breach blast radius.

## 4. Common Mistakes, Limitations & Troubleshooting

- **Mistake 1: Cross-linking research accounts via device telemetry.** Logging into Account A on home Wi-Fi and Account B on a research VM from the same browser extension profile links both accounts permanently in platform anti-abuse graphs.
- **Mistake 2: Leaving third-party community plugins enabled in Obsidian** with outbound network telemetry during sensitive cases. Use core offline Markdown editing only.

## 5. Ethical & Legal Boundaries

OSINT-ATLAS strictly prohibits creating deceptive accounts for pretexting, social engineering, catfishing, harassment, or accessing private non-public groups (`ETHICS.md`).

## 6. Knowledge Check & Certification Alignment

- **GOSI Alignment**: `GOSI-OBJ-02`, `SEC497-S1-01`, `SEC497-S1-04`.
- **Questions**:
  1. Why must research accounts never use your personal phone number as a 2FA recovery factor?
  2. What operational advantage does self-hosted ArchiveBox offer over public web-archiving websites for confidential corporate due diligence?
- **References**:
  1. ArchiveBox Repository (<https://github.com/ArchiveBox/ArchiveBox>, accessed 2026-12-16; MIT License).
  2. KeePassXC Documentation (<https://keepassxc.org/docs/>, accessed 2026-12-16; GPLv3+).

**Next Lesson**: [`02-13`: Professional OPSEC Workflow](02-13-professional-opsec-workflow.md)
