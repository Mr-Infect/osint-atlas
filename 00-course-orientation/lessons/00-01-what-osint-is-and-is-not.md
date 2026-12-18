# Lesson 00-01: What OSINT Is and Is Not — Scope, Careers, Ethics, and Law

- **Lesson ID**: `00-01`
- **Estimated Study Duration**: 90 minutes
- **Prerequisites**: None (Module 00 entry point)

## 1. Measurable Learning Objectives
By the end of this lesson, you will be able to:
1. Differentiate **Publicly Available Information (PAI)** from finished **Open-Source Intelligence (OSINT)**.
2. Classify activities as lawful OSINT versus unauthorized intrusion, credential misuse, or harassment.
3. Map beginner, intermediate, and advanced learning routes to five major OSINT career domains and the GIAC GOSI certification pathway.

## 2. Introduction
Open-Source Intelligence (OSINT) is one of the most misunderstood disciplines in cybersecurity and investigations. Beginners often equate OSINT with running automated username scanners or searching Google; conversely, non-practitioners sometimes confuse OSINT with hacking or illegal surveillance. Neither view is accurate. Professional OSINT is a rigorous analytical discipline that transforms lawfully accessible, publicly available observations into verified, decision-ready intelligence—while protecting both the subjects' legal rights and the investigator's operational security.

## 3. Fundamental Concepts (Progressive Levels 1–4)

### Level 1: Beginner Understanding
If anyone on the internet, in a public library, or at a government registry desk can view a record without bypassing a login wall or breaking a law, that raw record is **Publicly Available Information (PAI)**. When an analyst collects that record, verifies whether it is authentic and current, compares it with other facts, and answers a specific question for a decision-maker, the resulting product is **OSINT**.

### Level 2: Technical Understanding
"Open-source" refers to **public accessibility**, not open-source software licensing (though open-source tools are widely used). PAI spans six primary channels:
- **Public Web & Archives**: Indexed pages, RSS feeds, robots-permitted content, cached/archived snapshots.
- **Technical Infrastructure Metadata**: DNS records, RDAP/WHOIS registrations, BGP/ASN routing tables, Certificate Transparency (CT) logs.
- **Government & Corporate Filings**: Company registries, court dockets, patents, procurement awards, sanctions lists.
- **Media & Broadcasts**: News reports, press releases, public radio/ADS-B/AIS telemetry, satellite imagery.
- **Academic & Grey Literature**: Technical papers, conference slides, theses, standards RFCs.
- **Social & Community Platforms**: Public posts, code repositories, public forum profiles.

### Level 3: Professional Application
Raw collection is **not** intelligence. Dumping 500 domain names or 200 social profiles into a spreadsheet fails the intelligence standard because it lacks **validation**, **attribution confidence**, and **analytical judgment**. Furthermore, **passive** vs. **active** collection matters:
- *Passive OSINT* queries third-party indexes or public mirrors (e.g., Certificate Transparency logs or search caches) without sending packets directly to the subject's infrastructure.
- *Semi-passive / Direct public retrieval* sends normal HTTP GET or DNS queries to public servers, leaving standard access logs.
- *Intrusive / Unauthorized activity* (port scanning without permission, brute-forcing logins, exploiting misconfigurations, using stolen credentials) crosses out of OSINT into computer intrusion or active reconnaissance requiring explicit written authorization.

### Level 4: Advanced Analysis and Engineering
At an enterprise or evidentiary level—such as under the **Berkeley Protocol on Digital Open Source Investigations**—OSINT requires **end-to-end provenance**: every collected artifact must be reproducible or cryptographically preserved (SHA-256 hash + UTC acquisition timestamp + source URL/capture method), evaluated for source reliability and content credibility, and checked for alternative explanations before dissemination.

## 4. Technical Architecture & Decision Boundary

```mermaid
flowchart TD
    A["Investigation Question / Requirement"] --> B{"Is the target data publicly accessible without bypassing auth?"}
    B -- No --> C["STOP: Out of OSINT Scope (Requires Warrant, Contract, or Written Authorization)"]
    B -- Yes --> D{"Does collection risk harm, stalking, or TOS/legal violation?"}
    D -- Yes --> C
    D -- No --> E["Collect Publicly Available Information (PAI)"]
    E --> F["Preserve Artifact (UTC Timestamp + SHA-256 Hash)"]
    F --> G["Cross-Verify & Assess Reliability / Bias"]
    G --> H["Produce Actionable OSINT Report with Confidence Levels"]
```
*Caption: OSINT Legal, Ethical, and Analytical Boundary Flow (original diagram).*

## 5. Internal Working Principles: What OSINT Is vs. Is Not

| Dimension | What OSINT IS | What OSINT IS NOT |
|---|---|---|
| **Source Access** | Publicly accessible records, filings, feeds, broadcasts, technical registries | Bypassing authentication, credential stuffing, exploiting vulnerabilities, buying stolen PII |
| **Output** | Analyzed, verified, contextualized findings answering a requirement | Raw tool output, unverified screenshots, or uncorroborated rumors |
| **Legal Posture** | Lawful passive/authorized collection respecting privacy & data minimization | Doxxing, stalking, unauthorized interception, harassment |
| **Technical Stance** | Methodical, hypothesis-driven, reproducible | Blindly running 40 scripts and trusting every positive hit |

## 6. Professional Applications & Career Pathways

| Career Role | Typical OSINT Tasks | Primary OSINT-ATLAS Modules |
|---|---|---|
| **Cyber Threat Intelligence (CTI) Analyst** | Tracking threat actor infrastructure, domain pivots, malware distribution servers, public threat reports | `01`, `02`, `08`, `10`, `12`, `15` |
| **DFIR / SOC Analyst** | Enriching suspicious IPs/domains/email headers, validating phishing infrastructure | `01`, `04`, `08`, `12` |
| **Corporate Due Diligence Analyst** | Mapping shell companies, beneficial ownership, sanctions, litigation, supply-chain exposure | `01`, `03`, `09`, `12` |
| **Investigative Journalist / Fact-Checker** | Chronolocating user-generated video, verifying imagery provenance, countering disinformation | `01`, `06`, `07`, `12` |
| **Human Rights Investigator** | Preserving volatile online evidence under Berkeley Protocol standards for accountability | `01`, `02`, `07`, `12`, `15` |
| **External Attack Surface Analyst** | Inventorying authorized client domains, TLS certificates, cloud exposure, forgotten subdomains | `02`, `08`, `13`, `15` |

### Certification Learning Pathway (Independent Alignment)
OSINT-ATLAS supports self-paced readiness for the **GIAC Open Source Intelligence (GOSI)** examination (75 questions, 2 hours, 69% passing score per public GIAC specifications verified 2026-12-16) and covers the publicly documented domains of **SANS SEC497** plus advanced engineering topics (Modules `13`–`15`).
- **Beginner Route**: Modules `00` → `01` → `02` → `03` → `04` → `05`–`12` → `16`–`17`.
- **Intermediate Route**: Review `00`–`01` → focus on `02`, `04`, `07`, `08`, `09`, `10`, `13` → Capstones & Mock Exams.
- **Advanced Route**: Deep dive into `12`–`16` (automation pipelines, local AI RAG, specialization tracks, multi-path capstones).

## 7. Realistic Example
A small municipal IT team receives an alert about `update-portal-notice.example.com` (RFC 2606 example domain) contacting employees.
- **Wrong approach ("tool-chasing")**: Searching a single username database, seeing a random match for "admin", and concluding a specific employee created the domain.
- **OSINT approach**: Recording the exact alert scope, checking public RDAP creation date and nameservers passively, checking Certificate Transparency logs for sibling domains, checking whether any public corporate filings mention the registrant organization, preserving all HTTP/DNS outputs with SHA-256 hashes, and noting that privacy-redacted RDAP prevents attributing the domain to a named individual without legal process.

## 8. Methodology & Tool Selection Reasoning
Before selecting any tool, answer three questions:
1. **What exact question must be answered?** (Intelligence Requirement)
2. **Which public channel is authoritative for that question?** (e.g., RDAP for domain lifecycle, SEC/Companies House for corporate filings, ExifTool for file metadata—never use a social search tool for authoritative DNS data).
3. **What exposure or distortion does querying that source introduce?** (OPSEC and reliability trade-off).

## 9. Commands and Parameter Explanations

Verify the local OSINT-ATLAS environment and inspect the Ethical Policy (`Local processing`, `Read-only`):

```bash
# Command type: Local processing | Read-only
# Displays the repository CLI help and verifies package installation
osint-atlas --help
```
- `osint-atlas`: Unified CLI entry point installed in `.venv`.
- `--help`: Prints available subcommands (`hash`, `meta`, `manifest`, `validate`, `exam`) without modifying any file.

```bash
# Command type: Local processing | Read-only
# Validates curriculum coverage and question banks without network access
osint-validate --repo-root .
```
- `--repo-root .`: Points the validator to the current repository directory.

## 10. Step-by-Step Demonstration & Expected Output
Running `osint-atlas --help` in the activated virtual environment produces:

```text
usage: osint-atlas [-h] [--version] {hash,meta,manifest,validate,exam} ...

OSINT-ATLAS local investigation, evidence, and assessment CLI.

positional arguments:
  {hash,meta,manifest,validate,exam}
    hash                Compute or verify SHA-256/SHA-512/BLAKE2b evidence hashes
    meta                Extract safe local structural and filesystem metadata
    manifest            Generate or verify evidence chain-of-custody manifests
    validate            Validate curriculum alignment and assessment banks
    exam                Run practice quizzes and mock certification exams
```
*(Illustrative verified output matching `tools/osint_atlas/cli.py`.)*

## 11. Output Interpretation
If every subcommand renders cleanly, your local Python toolkit is operational. If `osint-atlas: command not found` appears, your `.venv` is not activated—use `.venv/bin/osint-atlas` or `source .venv/bin/activate`.

## 12. Common Mistakes & Troubleshooting
- **Mistake 1: Treating PAI as verified truth.** Public web pages can be spoofed, outdated, or planted as disinformation.
- **Mistake 2: Collecting real breach dumps containing private passwords/PII.** In addition to legal liability across jurisdictions, unverified dumps corrupt analysis and violate `ETHICS.md`.
- **Mistake 3: Skipping scope definition.** Without a written scope, investigations drift ("scope creep") and waste hours on irrelevant selectors.

## 13. Tool Limitations & Alternative Approaches
Automation scripts speed up repetitive retrieval, but **no tool replaces analyst judgment**. When APIs are rate-limited or offline, manual inspection of archived HTML, official PDF filings, and local structural parsers (`osint-meta`) avoids blind spots introduced by opaque third-party aggregators.

## 14. Legal and Ethical Considerations
- Always verify whether passive vs. direct interaction is permitted by organizational policy and local law.
- Respect **data minimization**: retain only artifacts relevant to the requirement; redact incidental personal information of uninvolved bystanders.
- Never misrepresent OSINT-ATLAS or personal work as law enforcement authority or official SANS/GIAC material.

## 15. Practical Laboratory
Proceed to [`lab-00-01`](../labs/lab-00-01-research-workspace-and-hash-verification/README.md) after finishing Lesson `00-03` to initialize an isolated workspace and verify evidence hashes.

## 16. Knowledge-Check Questions
1. Why is a raw list of 1,000 scraped social media bios considered PAI rather than OSINT?
2. Which boundary distinguishes OSINT from computer intrusion?
3. Why must every evidentiary artifact be hashed upon acquisition?
*(Verify your understanding with `osint-exam --module 00`.)*

## 17. Examination-Relevant Concepts (GOSI)
- `GOSI-OBJ-01`: Common goals of OSINT, legal/ethical limits, and fact-based documented processes.
- Distinguishing passive public collection from unauthorized active intrusion.
- Why documentation and repeatability are required for actionable intelligence.

## 18. Key Takeaways
- **OSINT = Publicly Available Information + Verification + Analysis + Contextual Reporting.**
- Legal and ethical scope is a hard boundary, not an afterthought.
- Evidence integrity begins at the moment of collection, not when writing the final report.

## 19. References
1. **GIAC Open Source Intelligence Certification (GOSI)** — GIAC. URL: <https://www.giac.org/certifications/open-source-intelligence-gosi> (Accessed: 2026-12-16). Topic: Official GOSI certification objectives and exam format. License: Copyright GIAC, LLC (descriptive reference).
2. **SEC497: Practical Open-Source Intelligence (OSINT)** — SANS Institute. URL: <https://www.sans.org/cyber-security-courses/practical-open-source-intelligence> (Accessed: 2026-12-16). Topic: Public syllabus sections. License: Copyright SANS Institute (descriptive reference).
3. **Berkeley Protocol on Digital Open Source Investigations** — OHCHR & Human Rights Center, UC Berkeley. URL: <https://www.ohchr.org/en/publications/policy-and-methodological-publications/berkeley-protocol-digital-open-source> (Accessed: 2026-12-16). Topic: Professional OSINT methodology, ethics, and digital evidence standards. License: Public institutional publication.
4. **Joint Publication 2-0: Joint Intelligence** — US Department of Defense. URL: <https://irp.fas.org/doddir/dod/jp2_0.pdf> (Accessed: 2026-12-16). Topic: Intelligence definitions and disciplines. License: US Government public domain.

## 20. Next Recommended Lesson
[`00-02`: Research Environment Setup, Virtualization, and Low-RAM Profiles](00-02-environment-setup-and-virtualization.md)
