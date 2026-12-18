# Lesson 00-04: Investigation Notebooks, Evidence Provenance, and Exam Indexing

- **Lesson ID**: `00-04`
- **Estimated Study Duration**: 90 minutes
- **Prerequisites**: [`00-03`](00-03-linux-networking-python-and-git-foundations.md)

## 1. Measurable Learning Objectives
By the end of this lesson, you will be able to:
1. Structure a reproducible investigation notebook separating **collection logs**, **raw preserved artifacts**, and **analytical inferences**.
2. Generate and verify a cryptographic **evidence manifest** (`SHA-256`) using `osint-manifest` and `osint-hash`.
3. Build a personal, keyword-indexed certification reference index suitable for open-book GIAC-style examinations and real-world case reviews.

## 2. Introduction
In real investigations—and in timed certification exams—memory fails under pressure. When an executive or courtroom asks *"Where did this domain linkage come from, and how do we know the webpage wasn't altered afterward?"*, an unorganized folder of unlabeled screenshots is useless. Similarly, during a 2-hour, 75-question exam, flipping blindly through hundreds of pages costs critical minutes. Systematic note-taking and structured indexing solve both problems.

## 3. Fundamental Concepts (Progressive Levels 1–4)

### Level 1: Beginner Understanding
An **investigation notebook** is a structured lab journal where you record *every step as you do it*: what you searched, when you searched it (in UTC), what you found, and where the saved file lives. An **exam index** is a sorted lookup table mapping key terms ("Admiralty Code", "RDAP", "`osint-hash`") to exact page numbers or file paths.

### Level 2: Technical Understanding
Open-source digital content is **volatile**: tweets get deleted, DNS records change TTLs, and pages update within minutes. Effective note-taking combines:
1. **Local Markdown Vaults (e.g., Obsidian, plain Markdown + Git)**: Plain-text, offline-first, linkable notes using `[[wikilinks]]` or relative links, with zero cloud lock-in.
2. **Automated Web Capture (e.g., Hunchly [commercial], ArchiveBox [open-source], or browser WARC/PDF exports + `osint-manifest`)**: Captures full DOM/headers alongside cryptographic hashes.
3. **Standardized Directory Layout**:
   ```text
   case-2026-001/
   ├── 00-scope-and-requirements.md
   ├── 01-collection-log.md
   ├── 02-analysis-and-hypotheses.md
   ├── 03-final-report.md
   └── evidence/
       ├── raw/
       └── manifest.json
   ```

### Level 3: Professional Application
Every entry in `01-collection-log.md` must follow the **4W + Hash** rule:
- **When**: ISO 8601 UTC timestamp (`2026-12-16T07:30:00Z`)—never ambiguous local timezones!
- **Where**: Exact URL, API endpoint, or local fixture path.
- **What / How**: Exact command or query executed.
- **Verification**: Filename in `evidence/raw/` and its SHA-256 digest recorded in `manifest.json`.

### Level 4: Advanced Analysis and Engineering
Under **NIST SP 800-86** and the **Berkeley Protocol**, analysts must separate **immutable raw acquisitions** (`evidence/raw/` marked read-only) from **derived working copies** (`analysis/`). Hashing immediately at acquisition—and re-verifying before reporting via `osint-manifest verify`—proves zero accidental corruption or tampering occurred between collection and publication.

## 4. Technical Architecture Diagram

```mermaid
flowchart TD
    Q["Intelligence Requirement & Scope"] --> LOG["01-collection-log.md (UTC Timestamp + Exact Query)"]
    LOG --> ACQ["Acquire Raw Artifact (HTML / JSON / Image / Text)"]
    ACQ --> RAW["evidence/raw/ (Read-Only Preservation)"]
    RAW --> MAN["osint-manifest create -> manifest.json (SHA-256)"]
    RAW --> ANA["02-analysis.md (Facts vs. Inferences)"]
    MAN --> VER["osint-manifest verify (Before Final Report)"]
    ANA --> RPT["03-final-report.md"]
    VER --> RPT
```
*Caption: Evidence Preservation and Investigation Notebook Architecture (original diagram).*

## 5. Building an Effective Certification Exam Index
For GIAC GOSI preparation (75 questions in 120 minutes ≈ 96 seconds per question), your index should be **sorted alphabetically** by concept, tool, flag, and protocol:

| Keyword / Term | Category | Concise Summary (1 Line) | Location |
|---|---|---|---|
| `Admiralty Code` | Methodology | Reliability A–F (source) + Credibility 1–6 (info) | `01/lessons/01-03.md#L40` |
| `ACH` | Analysis | Analysis of Competing Hypotheses; refute rather than confirm | `01/lessons/01-04.md#L55` |
| `osint-hash` | Tool | Streaming SHA-256/512/BLAKE2b evidence hashing & `--verify` | `00/tools/osint-hash.md` |
| `RFC 5737` | Networking | Doc IPv4 blocks: `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24` | `00/lessons/00-03.md` |

Rules for a high-performing index:
1. Build it **yourself** as you study—creating the index builds recall.
2. Add **cross-entries** (list both `SHA-256` under `S` and `Hashing, SHA-256` under `H`).
3. Keep summaries to **one line**; put deep syntax in cheat sheets.
4. Test your index during timed mock exams (`osint-exam --time-limit 120`).

## 6. Commands, Demonstration & Expected Output
Creating and verifying a case manifest (`Local processing`):
```bash
# Command type: Local processing
# Creates manifest.json with SHA-256 digests for all files in evidence/
.venv/bin/osint-manifest create ./evidence --case-id "CASE-2026-001" --collector "analyst-01"

# Command type: Local processing | Read-only
# Verifies every file listed in manifest.json matches its recorded SHA-256 hash
.venv/bin/osint-manifest verify ./evidence/manifest.json
```
Expected output:
```text
Wrote manifest (2 files) to evidence/manifest.json
OK: sample-note.txt
OK: target-headers.json
```

## 7. Common Mistakes & Troubleshooting
- **Recording local timestamps without UTC offset**: Causes timeline mismatches across international datasets (`09:00 EST` vs `14:00 UTC`). Always record UTC (`Z`).
- **Editing raw evidence files in place**: Invalidates the SHA-256 digest! Always copy to a working folder before normalizing or redacting.
- **Printing an unedited 300-page dump as an "exam index"**: Takes longer to search than reading the table of contents. Keep your index concise (5–15 pages).

## 8. Tool Limitations & Alternative Approaches
`osint-manifest` verifies integrity **after** a file lands on disk; it cannot prove the remote server did not serve deceptive content prior to capture. Pair local manifests with signed timestamping or archived WARC captures (Module 04) when provenance disputes are expected. Free alternatives to commercial Hunchly include **ArchiveBox**, **SingleFile** (browser extension), and structured **Obsidian + Git** vaults.

## 9. Legal and Ethical Considerations
Only capture evidence within authorized scope. Store manifests and raw evidence encrypted at rest (covered in Module 02 with GnuPG/KeePassXC) if any sensitive third-party attributes are present.

## 10. Practical Laboratory
Complete [`lab-00-02`](../labs/lab-00-02-investigation-notebook-and-evidence-workflow/README.md) to assemble an investigation notebook and verify a tampered vs. intact evidence manifest.

## 11. Knowledge-Check Questions
1. Why must investigation timelines standardize on UTC timestamps?
2. What happens to `osint-manifest verify` if a single whitespace character is added to a raw evidence file?
3. Why should key concepts appear under multiple alphabetical entries in an exam index?

## 12. Examination-Relevant Concepts (GOSI)
- `GOSI-OBJ-01` & `SEC497-S1-04`: Fact-based investigation documentation, timestamps, note-taking workflows (Obsidian, Hunchly/free alternatives), and evidence integrity.

## 13. Key Takeaways
- Standardize on **UTC timestamps**, **4W + Hash collection logs**, and **immutable raw evidence directories**.
- Cryptographic manifests (`SHA-256`) detect silent corruption and establish auditability.
- A personally authored alphabetical exam index dramatically improves speed and accuracy under timed exam conditions.

## 14. References
1. **NIST SP 800-86: Guide to Integrating Forensic Techniques into Incident Response** — NIST. URL: <https://csrc.nist.gov/pubs/sp/800/86/final> (Accessed: 2026-12-16). Topic: Evidence handling, integrity, and documentation. License: US Government public domain.
2. **Berkeley Protocol on Digital Open Source Investigations** — OHCHR & UC Berkeley HRC. URL: <https://www.ohchr.org/en/publications/policy-and-methodological-publications/berkeley-protocol-digital-open-source> (Accessed: 2026-12-16). Topic: Evidence preservation and documentation logs. License: Public institutional publication.

## 15. Next Recommended Lesson
Proceed to [Module 01: Intelligence Fundamentals (`01-01`)](../../01-intelligence-fundamentals/lessons/01-01-data-information-intelligence-and-lifecycle.md).
