# Lesson 10-11: Dark Web Information Source Classification

**Lesson ID:** `10-11` | **Estimated Study Duration:** 80 minutes | **Prerequisites:** `01-03`, `03-12`, `10-03` | **Classification:** Certification-Supporting (`GOSI-OBJ-01`)

## Learning Objectives
1. Classify dark web and cybercrime-ecosystem intelligence into rigorous primary vs. secondary source tiers.
2. Apply **Admiralty Reliability + Credibility (`A1`–`F6`)** grading without equating anonymous boasts with confirmed breaches.
3. Diagnose systematic deception drivers: financial extortion bluffing, clout farming, rival defamation, and circular aggregator mirroring.

---

## 1. Dark Web Intelligence Source Hierarchy

| Source Tier | Examples | Default Admiralty Anchor | Analytical Caution |
|---|---|---|---|
| **Tier 1: Verifiable Primary Official / Forensic** | Signed `CISA`/`FBI` advisories, corporate `SEC Form 8-K`, cryptographic `OpenPGP` signed releases, validated blockchain ledgers | `A–B / 1–2` | Advisories occasionally lag emerging intrusions; confirm scope dates |
| **Tier 2: Reputable Secondary CTI Research** | Named security vendor malware teardowns with reproducible hashes/YARA rules | `B / 2–3` | Check primary telemetry citations to avoid vendor echo loops (`08-17`) |
| **Tier 3: Extortion Claim & Unverified Breach Notices** | Ransomware leak-portal postings, forum "for sale" announcements | `D–E / 4–6` (Initially **Unconfirmed!**) | Actors routinely recycle years-old breach data or pad victim counts for leverage |
| **Tier 4: Anonymous Chitchat & Copy-Paste Channels** | Unattributed Telegram/forum rumors, repackaged aggregator dumps | `E–F / 5–6` | High rate of scams, impersonation, and circular amplification |

## 2. Why Anonymous Claims Fail Verification Alone
Threat actors face strong commercial incentives to deceive:
- **Recycled Old Breaches Re-Sold as "Fresh 2026"**: Re-packaging a 2018 public marketing list with new synthetic headers boosts forum sales value (`LAB-10-05`).
- **Impersonating Reputable Threat Brands**: Scammers spin up lookalike aliases or fake leak mirrors hoping panicked companies pay ransom without checking keys or real exfiltration proof!
- **Circular Reporting**: Aggregator Feed A copies an unverified forum post -> Vendor Blog B reports Feed A -> News Digest C cites Blog B (`cs-03-02`, `08-17`).

## 3. References & Next Steps
- [`SOP-DW-04: Source Credibility Assessment`](../methodologies/sop-dw-04-dark-web-source-credibility-assessment.md) & US JP 2-0 Admiralty System (`SOURCES.md`).
- **Next Lesson:** [10-12: Intelligence Requirements and Collection Planning](10-12-intelligence-requirements-and-collection-planning.md)
